# Credits – âm thanh

Tất cả âm thanh trong `assets/sfx/` đều có giấy phép **CC0 1.0 Universal** (public domain): dùng tự do, kể cả thương mại, không bắt buộc ghi công. Ghi nguồn ở đây để tiện tra cứu. Bản giấy phép gốc nằm trong `assets/licenses/`.

Khi build (`python build.py`), các file `.ogg` này được nhúng vào `Mystery_Box_Game_Offline.html` dưới dạng base64, nên game vẫn chạy offline bằng một file duy nhất.

## Free Match-3 Puzzle SFX – 10 Sounds (free sample v1.1)
- Tác giả: Lowbit Lab Audio & FX
- Nguồn: https://lowbitlab-retrofx.itch.io/free-puzzle-match3-sfx-sample
- File tải: "Free sample v1.1 - 10 sounds, WAV + OGG (CC0)" (2,1 MB), tải ngày 2026-12-16
- Giấy phép: CC0 1.0 Universal – `licenses/lowbitlab-match3-sample-LICENSE.txt`
- Dùng trong game:
  - `tile_select_01.ogg` – chọn chữ
  - `cascade_whoosh_01.ogg` – GIVE (nhường hộp)
  - `star_reward_03.ogg` – lộ điểm dương
  - `level_win_01.ogg` – nhạc chiến thắng (phần 2), kết quả hòa, điểm dương lớn

## Snowchip SFX – free sample
- Tác giả: fverconvertman-sudo
- Nguồn: https://fverconvertman-sudo.itch.io/snowchip-sfx
- File tải: `snowchip-sfx-free-sample.zip` (341 kB), tải ngày 2026-12-16
- Giấy phép: CC0 1.0 Universal – `licenses/snowchip-sample-LICENSE.txt`
- Dùng trong game:
  - `ui_click_01.ogg` – nhấn nút, tiếng tích khi điểm chạy
  - `ui_hover_01.ogg` – rê chuột lên hộp
  - `ui_confirm_01.ogg` – KEEP (giữ hộp)
  - `ui_cancel_01.ogg` – Undo
  - `ui_error_01.ogg` – lộ điểm âm
  - `ui_toggle_01.ogg` – bật âm thanh
  - `present_open_01.ogg` – nắp hộp bung ra
  - `pickup_coin_01.ogg` – lộ điểm dương (lớp phụ)
  - `jingle_victory_fanfare_02.ogg` – nhạc chiến thắng
  - `jingle_game_over_01.ogg` – lộ điểm âm lớn (-300 trở xuống)

## Tự tạo bằng Web Audio API
- Trống hồi hộp lúc mở hộp, tiếng chũm chọe, tiếng "wah-wah" khi điểm âm: tạo bằng code trong game, không dùng file.
