"""Kiểm tra thẻ định dạng trong mô tả sản phẩm người bán đăng lên Tiki."""


def find_tags(text):
    """Có sẵn. List các bộ (vị trí, thẻ) theo thứ tự xuất hiện; thẻ là chuỗi dạng <ten>, </ten> hoặc <ten/> với ten chỉ gồm chữ cái."""
    tags = []
    i = 0
    while i < len(text):
        if text[i] == "<":
            end = text.find(">", i)
            if end != -1:
                inner = text[i + 1:end]
                core = inner[1:] if inner.startswith("/") else inner
                core = core[:-1] if core.endswith("/") and not inner.startswith("/") else core
                if core.isalpha():
                    tags.append((i, text[i:end + 1]))
                    i = end + 1
                    continue
        i += 1
    return tags



def check_tags(text):
    """None nếu hợp lệ, ngược lại trả về lỗi đầu tiên."""
    tags = find_tags(text)
    stack = []

    for position, tag in tags:
        if tag.endswith("/>"):
            continue

        if tag.startswith("</"):
            tag_name = tag[2:-1].lower()

            if len(stack) == 0:
                return (f"Thẻ {tag} ở vị trí {position} không có thẻ mở")
            
            open_name, open_position, open_tag = stack[-1]

            if tag_name != open_name:
                return (f"Thẻ {tag} ở vị trí {position} không khớp với {open_tag} ở vị trí {open_position}")

            stack.pop()

        else:
            tag_name = tag[1:-1].lower()
            open_tag = f"<{tag_name}>"
            stack.append((tag_name, position, open_tag))

    if len(stack) > 0:
        open_name, open_position, open_tag = stack[-1]
        return (f"Thẻ {open_tag} ở vị trí {open_position} chưa đóng")

    return None


def review_message(text):
    """Dòng kết quả duyệt mô tả."""
    error = check_tags(text)
    if error is not None:
        return f"Từ chối: {error}"
    tag_count = len(find_tags(text))
    return f"Hợp lệ ({tag_count} thẻ)."



if __name__ == "__main__":
    samples = [
        "<b>Tai nghe</b> <i>chống ồn</i><br/>Pin <b>30 giờ</b>",
        "<b>Giảm <i>50%</b></i>",
        "Giá < 100k, </u>bảo hành 12 tháng",
        "<B>Hàng chính hãng</b>",
        "<ul><li>Màu đen<li>Màu trắng</ul>",
        "Không có thẻ nào",
    ]
    for text in samples:
        print(review_message(text))
