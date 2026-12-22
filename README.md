# 美式发音跟读台（简洁完整版 v2 · 12 核心句 + 2 情景对话）

- `american_pronunciation_trainer_v2.html` — 极简一页式跟读网页（取消顶部多余标签，左侧统一收录核心 12 句与 2 段情景对话，低频设置收进右上角 `⚙ 设置`）
- `build_audio_pack.py` — 一键 `edge-tts` 神经美音生成 + `WordBoundary` 精准词级时间戳 + Base64 单文件离线打包脚本
- `audio_manifest.json` — 全部 22 句的书面拼写、口语诱导文本与音色清单
- `elevenlabs_director_script.md` — 全部 22 句的 ElevenLabs `Eleven v3 / v4` 配音提示词清单

## 快速升级为最正宗美音 MP3（推荐）

在解压后的文件夹内打开终端执行：

```bash
pip install -U edge-tts
python build_audio_pack.py
```

完成后会生成自带全部 22 条离线音频的单文件 `american_pronunciation_trainer_v2_embedded.html`。

若用 ElevenLabs (`Eleven v3 / v4`) 精修了重点句（推荐 `s04`、`s06`、`s08`、`s09`、`s10`、`s12`、`d1_5`、`d2_3`），将 MP3 重命名为 `audio/<id>.mp3` 覆盖原文件后执行：

```bash
python build_audio_pack.py --pack-only
```

也可以直接在网页右上角 `⚙ 设置` 中批量拖入 MP3（浏览器自动持久化保存）。
