# TODO

_Cập nhật: 2026-12-17 — sau khi gộp nâng cấp game_

## Đang làm tiếp theo
1. Người dùng thử game trên máy thật: Fullscreen, nghe âm thanh, chơi với lớp. Chờ phản hồi.

## Session phụ đang chạy
| Tên | ID | Task | Nhánh | Trạng thái |
|-----|----|------|-------|------------|

## Chờ (phụ thuộc / chờ người dùng)
- (chưa có)

## Đã xong gần đây
- Sửa `luật chơi.docx` cho khớp game: bộ điểm đồng pha, mở hộp ngay sau KEEP/GIVE, hộp 3D, âm thanh CC0, END GAME/Resume
- Nâng cấp game: hộp 3D CSS, mở hộp hồi hộp, âm thanh CC0 itch.io, END GAME, bộ điểm đồng pha (nhánh feature/game-upgrade-3d-sound, đã gộp vào main)
- Nối thư mục với repo, cài quy trình session-relay.

## Ghi chú & quyết định đã chốt
- Sửa game ở `src/game.html`, rồi chạy `python build.py` để tạo `Mystery_Box_Game_Offline.html` (một file, chạy offline).
- Hai bộ điểm xếp đồng pha (cùng vòng thì cùng dấu, cỡ gần nhau) — để giảm độ lệch giữa hai đội khi chơi dở ván; không nhìn điểm hiện tại.
- Bấm KEEP/GIVE là mở hộp luôn, không có nút OPEN THE BOX.
