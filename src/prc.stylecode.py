def style_code(code, colors, count):
    print(f"품번: {code}, 컬러명: {'||'.join(colors)}, 컬러수: {count}")

if __name__ == '__main__':
    styles = [
        {'code': 'CP77', 'colors': ['blue', 'white', 'yellow']},
        {'code': 'CP66', 'colors': ['black', 'pink']}
    ]

    for style in styles:
        code = style['code']
        colors = style['colors']
        count = len(colors)
        style_code(code, colors, count)


