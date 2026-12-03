# Đồ án cuối kỳ Thị giác máy tính — Nhóm F

## Đo lường xuyên phối cảnh từ một ảnh

Đồ án ước lượng chiều cao của vật thể từ một ảnh phối cảnh khi biết chiều cao của một vật tham chiếu. Notebook dùng Canny để phát hiện cạnh, Hough để tìm đoạn thẳng và RANSAC để ước lượng các điểm tụ. Các điểm tụ và đường chân trời giúp xác định quan hệ phối cảnh khi đo.

## Tệp chính trong `ProjectEnd/`

| Tệp hoặc thư mục | Nội dung |
| --- | --- |
| [`data/`](ProjectEnd/data/) | 10 ảnh dùng để thử nghiệm phép đo ở các khoảng cách chụp, mức zoom và góc nhìn khác nhau. |
| [`ProjectFinal.ipynb`](ProjectEnd/ProjectFinal.ipynb) | Notebook triển khai quy trình ước lượng chiều cao, kiểm thử và trình bày kết quả thí nghiệm. |
| [`duongray.jpg`](ProjectEnd/duongray.jpg) | Ảnh đường ray dùng để khảo sát ảnh hưởng của tiền xử lý đến việc tìm đoạn thẳng và điểm tụ. |

Mở notebook trong Jupyter hoặc VS Code từ thư mục `ProjectEnd/`. Nếu một cell dùng đường dẫn tuyệt đối, hãy sửa đường dẫn đó theo vị trí ảnh trên máy của bạn.
