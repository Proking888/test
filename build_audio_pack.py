#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
美式发音综合跟读台 · 一键音频生成与 Base64 内嵌打包工具 (v2.0)

用法示例 (Windows / macOS / Linux 通用)：
  1. 安装依赖 (建议保持最新版，避免微软服务端变更导致的 403):
       pip install -U edge-tts

  2. 一键生成全部 22 句美音 MP3 + 精准词级时间戳 + 内嵌进单文件 HTML:
       python build_audio_pack.py

  3. 用 ElevenLabs (Eleven v3 / v4) 精修某几句后，只需覆盖 audio/s04.mp3 等文件，再执行:
       python build_audio_pack.py --pack-only

  4. 只重生成指定句子:
       python build_audio_pack.py --only s04,s08,d1_5 --force

  5. 若已安装 ffmpeg，默认会额外压成 64kbps 单声道 MP3 用于内嵌 (原文件保留在 audio/ 中)；
     想保留原始码率内嵌，加上 --raw 参数即可。
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Any

MARKER_START = "/*__AUDIO_PACK_START__*/"
MARKER_END = "/*__AUDIO_PACK_END__*/"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


async def synth_one_edge_tts(
    track: Dict[str, Any],
    mp3_path: Path,
    retries: int = 3,
) -> Dict[str, Any]:
    try:
        import edge_tts
    except ImportError:
        raise RuntimeError(
            "未检测到 edge-tts。请先执行: pip install -U edge-tts"
        )

    text = track["tts_text"]
    voice = track["voice"]
    rate = track.get("rate", "+0%")
    last_err = None

    for attempt in range(1, retries + 1):
        try:
            comm = edge_tts.Communicate(
                text=text,
                voice=voice,
                rate=rate,
                boundary="WordBoundary",
            )
            audio_buf = bytearray()
            words: List[Dict[str, Any]] = []

            async for chunk in comm.stream():
                ctype = chunk.get("type")
                if ctype == "audio":
                    audio_buf.extend(chunk["data"])
                elif ctype == "WordBoundary":
                    offset_ticks = chunk.get("offset", 0)
                    dur_ticks = chunk.get("duration", 0)
                    start_s = round(offset_ticks / 10_000_000, 3)
                    end_s = round((offset_ticks + dur_ticks) / 10_000_000, 3)
                    words.append({
                        "text": chunk.get("text", ""),
                        "start": start_s,
                        "end": end_s,
                    })

            if not audio_buf:
                raise RuntimeError("服务端未返回音频数据 (audio_buf 为空)")

            mp3_path.parent.mkdir(parents=True, exist_ok=True)
            mp3_path.write_bytes(audio_buf)

            duration_s = words[-1]["end"] + 0.15 if words else 0.0
            return {
                "source": "edge-tts",
                "voice": voice,
                "sha256": sha256_file(mp3_path),
                "duration": round(duration_s, 3),
                "words": words,
            }
        except Exception as exc:
            last_err = exc
            if attempt < retries:
                print(f"    [重试 {attempt}/{retries}] {track['id']} 失败: {exc}")
                await asyncio.sleep(1.5 * attempt)

    raise RuntimeError(
        f"合成 {track['id']} 失败: {last_err}\n"
        f"提示: 若遇到 403 错误，请升级到最新 edge-tts: pip install -U edge-tts"
    )


def maybe_compress_mp3(src: Path, ffmpeg_bin: str | None, raw: bool) -> bytes:
    """若检测到 ffmpeg 且未指定 --raw，则压缩为 24kHz 单声道 64kbps MP3（显著减小单文件 HTML 体积）。"""
    if raw or not ffmpeg_bin:
        return src.read_bytes()

    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
        tmp_path = Path(tmp.name)

    try:
        cmd = [
            ffmpeg_bin,
            "-y",
            "-loglevel", "error",
            "-i", str(src),
            "-ac", "1",
            "-ar", "24000",
            "-b:a", "64k",
            str(tmp_path),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and tmp_path.exists() and tmp_path.stat().st_size > 0:
            data = tmp_path.read_bytes()
            return data if len(data) < src.stat().st_size else src.read_bytes()
        return src.read_bytes()
    finally:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)


def probe_duration_ffprobe(src: Path, ffprobe_bin: str | None) -> float:
    if not ffprobe_bin:
        return 0.0
    try:
        res = subprocess.run(
            [
                ffprobe_bin,
                "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                str(src),
            ],
            capture_output=True,
            text=True,
        )
        if res.returncode == 0 and res.stdout.strip():
            return round(float(res.stdout.strip()), 3)
    except Exception:
        pass
    return 0.0


def inject_pack_into_html(template_path: Path, out_path: Path, pack: Dict[str, Any]) -> None:
    html = template_path.read_text(encoding="utf-8")
    i_start = html.find(MARKER_START)
    i_end = html.find(MARKER_END)
    if i_start == -1 or i_end == -1 or i_end <= i_start:
        raise RuntimeError(
            f"在 {template_path} 中未找到内嵌标记 {MARKER_START} ... {MARKER_END}"
        )

    payload_json = json.dumps(pack, ensure_ascii=False, separators=(",", ":"))
    new_html = (
        html[: i_start + len(MARKER_START)]
        + payload_json
        + html[i_end:]
    )
    out_path.write_text(new_html, encoding="utf-8")


async def run(args: argparse.Namespace) -> None:
    base_dir = Path(args.dir).resolve()
    manifest_path = base_dir / args.manifest
    if not manifest_path.exists():
        raise FileNotFoundError(f"找不到清单文件: {manifest_path}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    audio_dir = base_dir / manifest.get("audio_dir", "audio")
    audio_dir.mkdir(parents=True, exist_ok=True)
    meta_path = audio_dir / "timestamps.json"

    existing_meta: Dict[str, Any] = {}
    if meta_path.exists():
        try:
            existing_meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except Exception:
            existing_meta = {}

    only_set = {x.strip() for x in args.only.split(",") if x.strip()} if args.only else None
    tracks = manifest["tracks"]

    # Step 1: 合成音频（跳过 --pack-only 模式或已存在文件）
    if not args.pack_only:
        generated = 0
        for idx, track in enumerate(tracks, 1):
            tid = track["id"]
            if only_set and tid not in only_set:
                continue
            mp3_path = audio_dir / f"{tid}.mp3"
            if mp3_path.exists() and not args.force:
                print(f"[{idx:02d}/{len(tracks)}] 跳过已存在: {mp3_path.name}")
                continue
            print(f"[{idx:02d}/{len(tracks)}] 合成 {tid} ({track['voice']}) -> {track['tts_text'][:42]}...")
            meta = await synth_one_edge_tts(track, mp3_path)
            existing_meta[tid] = meta
            generated += 1
        meta_path.write_text(json.dumps(existing_meta, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"音频合成阶段完成，本次新增/更新 {generated} 条。\n")
    else:
        print("已启用 --pack-only：跳过 TTS 合成，直接打包 audio/ 中的现有 MP3。\n")

    # Step 2: 压缩 + Base64 打包
    ffmpeg_bin = shutil.which("ffmpeg")
    ffprobe_bin = shutil.which("ffprobe")
    if ffmpeg_bin and not args.raw:
        print(f"检测到 ffmpeg ({ffmpeg_bin})，内嵌音频将压缩为 24kHz 单声道 64kbps MP3（原文件保留无损）。")
    elif not args.raw:
        print("未检测到 ffmpeg，将直接内嵌原始 MP3 bytes（效果同样可用，体积略大）。")

    pack: Dict[str, Any] = {}
    missing: List[str] = []
    custom_count = 0
    raw_total_bytes = 0

    for track in tracks:
        tid = track["id"]
        mp3_path = audio_dir / f"{tid}.mp3"
        if not mp3_path.exists():
            missing.append(tid)
            continue

        cur_sha = sha256_file(mp3_path)
        meta = existing_meta.get(tid, {})

        # 若文件哈希与 edge-tts 生成时不同（说明用户替换成了 ElevenLabs/真人 MP3），清空旧时间戳以免切片错位
        if meta.get("sha256") == cur_sha and meta.get("source") == "edge-tts":
            source = "edge-tts"
            voice_label = meta.get("voice", track["voice"])
            words = meta.get("words", [])
            duration = meta.get("duration", 0.0)
        else:
            source = "custom-mp3"
            voice_label = "Custom / ElevenLabs"
            words = []
            duration = probe_duration_ffprobe(mp3_path, ffprobe_bin)
            custom_count += 1

        mp3_bytes = maybe_compress_mp3(mp3_path, ffmpeg_bin, args.raw)
        raw_total_bytes += len(mp3_bytes)
        b64 = base64.b64encode(mp3_bytes).decode("ascii")

        pack[tid] = {
            "mime": "audio/mpeg",
            "source": source,
            "voice": voice_label,
            "duration": duration,
            "words": words,
            "b64": b64,
        }

    # Step 3: 注入 HTML
    template_path = base_dir / manifest.get("target_html", "american_pronunciation_trainer_v2.html")
    out_path = template_path if args.in_place else (base_dir / manifest.get("output_html", "american_pronunciation_trainer_v2_embedded.html"))
    inject_pack_into_html(template_path, out_path, pack)

    html_mb = out_path.stat().st_size / (1024 * 1024)
    print(
        f"\n打包成功！已内嵌 {len(pack)}/{len(tracks)} 条音频"
        f"（其中替换/精修 MP3: {custom_count} 条）。"
    )
    print(f"原始压缩音频总计: {raw_total_bytes / 1024:.1f} KB")
    print(f"输出单文件 HTML: {out_path} ({html_mb:.2f} MB)")
    if missing:
        print(f"注意：以下 ID 未找到 MP3（网页会自动使用美音 TTS 兜底）: {', '.join(missing)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="生成并内嵌美式发音跟读台音频包")
    parser.add_argument("--dir", default=".", help="工作目录（默认当前目录）")
    parser.add_argument("--manifest", default="audio_manifest.json", help="清单 JSON 文件名")
    parser.add_argument("--pack-only", action="store_true", help="跳过 TTS，仅重新打包 audio/ 中的 MP3")
    parser.add_argument("--force", action="store_true", help="强制重新合成已存在的 MP3")
    parser.add_argument("--only", default="", help="仅合成指定 ID，逗号分隔，如 s04,s08")
    parser.add_argument("--raw", action="store_true", help="不经 ffmpeg 压缩，直接内嵌原始 MP3")
    parser.add_argument("--in-place", action="store_true", help="直接写入模板 HTML 而非生成 _embedded 文件")
    args = parser.parse_args()
    asyncio.run(run(args))


if __name__ == "__main__":
    main()
