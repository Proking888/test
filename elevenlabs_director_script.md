# ElevenLabs (Eleven v3 / v4) 导演版配音脚本（全部 22 句）

> **用法说明**：先用 `python build_audio_pack.py` 一键铺好全套 `edge-tts` 美音 MP3；如果听完发现哪几句（强烈推荐优先精修 **S04、S06、S08、S09、S10、S12、D1-5、D2-3**）语调还不够“活”，就把下面对应的 **ElevenLabs 提示词** 粘贴进 ElevenLabs 免费版（模型选 **Eleven v3** 或 **Eleven v4**，**不要用 SSML `<break>` 标签**），挑一条最地道的美音生成下载，重命名为 `audio/<id>.mp3` 覆盖原文件，再跑 `python build_audio_pack.py --pack-only` 即可无缝打包进单文件网页！

- **建议音色组合**：男声选自然放松的日常美音（General American），女声选温暖明亮的日常美音（Dialogue 1 & 2 中 `M` 对应 `A/Alex`，`F` 对应 `B/Maya`）。
- **控制技巧**：Eleven v3 / v4 使用方括号 Audio Tags（如 `[casual]`、`[pause]`、`[questioning]`、`[emphasized]`、`[understated]`）和 **全大写单词** 控制重音；如语调仍不满意，同一句重抽 2～3 次挑最自然的一条即可。

| ID | 角色 | 目标文件名 | ElevenLabs v3/v4 粘贴文本 | 听觉验收重点 |
| :--- | :---: | :--- | :--- | :--- |
| `s01` | 男 (M) | `audio/s01.mp3` | `[casual, natural pace] I wanna get a cup of water for the TRIP.` | 确保 want to 读成自然的 /wɑːnə/，get a / water 为轻快闪音，句尾 trip 果断降调。 |
| `s02` | 女 (F) | `audio/s02.mp3` | `[natural, crisp conversational pace] He checks his emails, washes the dishes, [pause] and brings back THREE bags.` | 前两项 emails、dishes 用自然未完微升调，最后一项 bags 稳稳落下。 |
| `s03` | 男 (M) | `audio/s03.mp3` | `[natural storytelling] Last night, I packed my bag, called my friend, [pause] and waited for a CAB.` | packed、called 保持单音节不拖出多余元音；waited 自然闪音为两音节。 |
| `s04` | 女 (F) | `audio/s04.mp3` | `[questioning, warm] Did you tell him I would've called? [pause] Don't you think that's BETTER?` | 前句 Yes/No 问句从 called 明显上扬；后句既可温和上扬征求认同，也可试着降调反诘。 |
| `s05` | 男 (M) | `audio/s05.mp3` | `[friendly, casual] Go ahead and see if the apple is ready to EAT.` | 注意滑动衔接要轻柔顺带，不要刻意硬塞 /w/ 或 /j/ 音节；句尾 eat 拉紧长音 /iː/。 |
| `s06` | 女 (F) | `audio/s06.mp3` | `[warmly, genuine smile] I really LOVE that we can visit my mother next month.` | love 给一个温暖的情感小尖峰（先升后落）；连词 that 与肯定 can 都要轻快弱读。 |
| `s07` | 男 (M) | `audio/s07.mp3` | `[casual, relaxed conversational] You gotta try this; [pause] I'm gonna have to go soon, though I used to stay all day.` | 这是口语高频块专项：让 gotta / gonna / hafta / yoosta 全都在自然语速里滑出来。 |
| `s08` | 女 (F) | `audio/s08.mp3` | `[emphatic contrast] I can press the button, [pause] but I [emphasized] CAN'T climb that mountain today. [sighs] I didn't sleep.` | 突出 unstressed can /kən/ 与 stressed CAN'T /ˈkænt/ 的鲜明对比；button 与 mountain 用自然美音喉塞停顿。 |
| `s09` | 男 (M) | `audio/s09.mp3` | `[casual, questioning] Where do you wanna meet? [pause] At the cafe, the park, or the station?` | Where...? 一定要用自然的降调（不要按中文习惯尾音上挑！）；后面三选一用 ↗, ↗, ↘。 |
| `s10` | 女 (F) | `audio/s10.mp3` | `[conversational] It's pretty cold, isn't it? [pause] [understated, hesitant] The food was GOOD, though.` | 前句用期待附和的降调反义疑问；后句在 good 上做出犹豫的降升调，流露出“但其他一般”的潜台词。 |
| `s11` | 男 (M) | `audio/s11.mp3` | `[clear, deliberate natural pace] The girl won't take cool milk back to work; [pause] she wants a good BAG.` | 专攻美音核心音色：girl/work 饱满 /ɜːr/，won't vs wants，cool vs good，back 短 vs bag 长。 |
| `s12` | 女 (F) | `audio/s12.mp3` | `[warm, natural pace] I miss you as you drive to the train. [pause] Here's twenty minutes to reCORD our first REcord.` | 听清两个 record 的重音倒转（动词在后 reCORD / 名词在前 REcord），以及 miss you / as you 的顺滑同化。 |
| `d1_1` | 男 (M) | `audio/d1_1.mp3` | `[friendly, casual] Hey, what are you gonna do this Saturday?` | Wh- 疑问句收降，Saturday 闪音自然轻快。 |
| `d1_2` | 女 (F) | `audio/d1_2.mp3` | `[natural, checking phone] Let me check. [pause] I CAN'T go in the morning, but I'm free at TWO.` | 突出对比重音：morning 对比 two，同时 can't 清晰重读。 |
| `d1_3` | 男 (M) | `audio/d1_3.mp3` | `[upbeat, friendly] Great! Do you want coffee, tea, or lunch?` | 标准三选一选择疑问句：coffee ↗, tea ↗, lunch ↘。 |
| `d1_4` | 女 (F) | `audio/d1_4.mp3` | `[casual, slightly wry] Coffee works. Give me a ride, though. [pause] My car still has to be fixed.` | 注意 give me → gimme、has to → hasta 清化、fixed → /fɪkst/ 单音节。 |
| `d1_5` | 男 (M) | `audio/d1_5.mp3` | `[checking playfully, questioning] You'll be ready by two, won't you?` | 这是真的向对方确认的反义疑问句，won't you 结尾上扬 ↗。 |
| `d2_1` | 女 (F) | `audio/d2_1.mp3` | `[curious, slightly surprised] Didn't you finish the presentation last night?` | 否定一般疑问句上扬 ↗；didn't you 融合成 /ˈdɪdntʃə/，last night 省 t。 |
| `d2_2` | 男 (M) | `audio/d2_2.mp3` | `[slightly frustrated, natural] Not really. [pause] The internet kept cutting out, so I couldn't upload it.` | 注意短答 Not really、internet 弱化 t、cutting 闪音、upload it 辅元连读。 |
| `d2_3` | 女 (F) | `audio/d2_3.mp3` | `[sympathetic, surprised] Oh, I did TOO! [pause] My router wouldn't even turn ON.` | 接话短答：突出 I 与 TOO 的强烈共鸣，router 闪音，turn on 连读。 |
| `d2_4` | 男 (M) | `audio/d2_4.mp3` | `[relieved, then casual questioning] At least we saved the backup. [pause] You still want me to reCORD it?` | saved 保持单音节 /seɪvd/；口语省略句尾上扬 ↗；动词 record 重音在后并连读 it。 |
| `d2_5` | 女 (F) | `audio/d2_5.mp3` | `[agreeing, lighthearted shrug] Yeah, I DO. [pause] It's better than starting over, though.` | 强调肯定短答 I DO；两个美音闪音 better / starting；句尾保留轻微转折韵味。 |

## edge-tts 诱导口语化文本对照表

以下 `tts_text` 已写入 `audio_manifest.json`，脚本会自动发送给 `edge-tts`（屏幕显示的仍然是标准书面拼写）：

| ID | 屏幕标准拼写 | 发送给 TTS 的口语诱导文本 |
| :--- | :--- | :--- |
| `s01` | I want to get a cup of water for the trip. | `I wanna get a cup of water for the trip.` |
| `s07` | You've got to try this; I'm going to have to go soon, though I used to stay all day. | `You gotta try this. I'm gonna have to go soon, though I used to stay all day.` |
| `s08` | I can press the button, but I can't climb that mountain today—I didn't sleep. | `I can press the button, but I CAN'T climb that mountain today. I didn't sleep.` |
| `s09` | Where do you want to meet—at the cafe, the park, or the station? | `Where do you wanna meet? At the cafe, the park, or the station?` |
| `s12` | I miss you as you drive to the train—here's twenty minutes to record our first record. | `I miss you as you drive to the train. Here's twenty minutes to record our first record.` |
| `d1_1` | Hey, what are you going to do this Saturday? | `Hey, what are you gonna do this Saturday?` |
| `d1_2` | Let me check. I can't go in the morning, but I'm free at two. | `Let me check. I CAN'T go in the morning, but I'm free at two.` |
| `d1_4` | Coffee works. Give me a ride, though—my car still has to be fixed. | `Coffee works. Give me a ride, though. My car still has to be fixed.` |
| `d2_5` | Yeah, I do—it's better than starting over, though. | `Yeah, I do. It's better than starting over, though.` |
