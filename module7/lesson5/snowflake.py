import math
import random

from PIL import Image, ImageDraw


def polar(origin, angle, length):
    """Точка на відстані length від origin під кутом angle (градуси)."""
    a = math.radians(angle)
    return (origin[0] + length * math.cos(a), origin[1] + length * math.sin(a))


def draw_line(draw, start, end, color, width):
    """Лінія з заокругленими кінцями."""
    draw.line([start, end], fill=color, width=width)
    r = width / 2
    for x, y in (start, end):
        draw.ellipse((x - r, y - r, x + r, y + r), fill=color)


def draw_arm(draw, center, angle, length, branches, branch_angle, color, width):
    """Один промінь сніжинки з бічними гілочками.

    branches - список пар (позиція на промені 0..1, довжина гілки 0..1).
    """
    draw_line(draw, center, polar(center, angle, length), color, width)
    for position, size in branches:
        base = polar(center, angle, length * position)
        for side in (-1, 1):
            end = polar(base, angle + side * branch_angle, length * size)
            draw_line(draw, base, end, color, max(1, round(width * 0.75)))


def draw_polygon(draw, center, radius, sides, color, width, filled=False, rotation=-90):
    """Правильний многокутник (шестикутна пластинка, ромб тощо)."""
    pts = [polar(center, rotation + i * 360 / sides, radius) for i in range(sides)]
    if filled:
        draw.polygon(pts, fill=color)
    for a, b in zip(pts, pts[1:] + pts[:1], strict=False):
        draw_line(draw, a, b, color, width)


def draw_diamond(draw, base, angle, length, color, width, filled):
    """Витягнутий ромб, що росте з точки base у напрямку angle."""
    middle = polar(base, angle, length / 2)
    pts = [
        base,
        polar(middle, angle + 90, length * 0.22),
        polar(base, angle, length),
        polar(middle, angle - 90, length * 0.22),
    ]
    if filled:
        draw.polygon(pts, fill=color)
    for a, b in zip(pts, pts[1:] + pts[:1], strict=False):
        draw_line(draw, a, b, color, width)


def draw_tip(draw, point, angle, size, kind, color, width):
    """Прикраса на кінці променя."""
    thin = max(1, round(width * 0.75))
    if kind == "fork":
        for turn in (-45, 45):
            draw_line(draw, point, polar(point, angle + turn, size), color, thin)
    elif kind == "diamond":
        draw_diamond(
            draw, polar(point, angle + 180, size / 2), angle, size, color, thin, True
        )
    elif kind == "hexagon":
        draw_polygon(draw, point, size * 0.45, 6, color, thin, rotation=angle)
    elif kind == "dot":
        r = size * 0.25
        draw.ellipse(
            (point[0] - r, point[1] - r, point[0] + r, point[1] + r), fill=color
        )


# Готові типи сніжинок
STYLES = {
    "classic": dict(
        branches=((0.35, 0.28), (0.57, 0.24), (0.78, 0.15)), branch_angle=50
    ),
    "fern": dict(
        branches=tuple((0.2 + i * 0.14, 0.34 - i * 0.05) for i in range(5)),
        branch_angle=60,
        tip="fork",
        sub=True,
    ),
    "plate": dict(
        branches=((0.68, 0.22),),
        branch_angle=60,
        tip="hexagon",
        core="plate",
        core_size=0.42,
    ),
    "diamond": dict(
        branches=((0.5, 0.28),),
        branch_angle=60,
        tip="diamond",
        core="hexagon",
        core_size=0.25,
        diamonds=True,
    ),
    "star": dict(
        branches=((0.45, 0.3), (0.7, 0.18)),
        branch_angle=35,
        tip="dot",
        core="star",
        core_size=0.3,
    ),
    "lace": dict(
        branches=((0.4, 0.3), (0.72, 0.2)),
        branch_angle=60,
        tip="fork",
        core="rings",
        core_size=0.55,
    ),
}


def random_style():
    """Випадкові параметри гілочок, кінчиків та серединки."""
    branches = tuple(random_branches(random.randint(1, 4)))
    branch_angle = random.choice((35, 45, 60, 70))
    tip = random.choice((None, "fork", "diamond", "hexagon", "dot"))
    core, core_size = random.choice(
        ((None, 0), ("plate", 0.3), ("hexagon", 0.35), ("star", 0.3), ("rings", 0.5))
    )
    return dict(
        branches=branches,
        branch_angle=branch_angle,
        tip=tip,
        core=core,
        core_size=core_size,
        sub=random.random() < 0.25,
        diamonds=random.random() < 0.25,
    )


def style_params(style):
    """Параметри draw_snowflake за назвою стилю."""
    return random_style() if style == "random" else dict(STYLES[style])


def random_branches(count):
    """Випадкові гілочки: список пар (позиція, довжина)."""
    result = []
    for i in range(count):
        position = 0.25 + 0.6 * (i + random.random() * 0.5) / count
        size = random.uniform(0.25, 0.45) * (1.1 - position)
        result.append((position, size))
    return result


def draw_snowflake(
    draw,
    center,
    radius,
    color="white",  # колір
    width=4,  # товщина головних ліній
    arms=6,  # кількість променів
    rotation=0,  # поворот, градуси
    branches=((0.35, 0.28), (0.57, 0.24), (0.78, 0.15)),  # (позиція, довжина)
    branch_angle=50,  # кут гілочок до променя
    tip=None,  # None, "fork", "diamond", "hexagon", "dot"
    core=None,  # None, "plate", "hexagon", "star", "rings"
    core_size=0.3,  # розмір серединки (частка радіуса)
    sub=False,  # маленькі гілочки на гілочках
    diamonds=False,  # ромби замість гілочок
):
    """Малює одну сніжинку на вже створеному полотні."""
    thin = max(1, round(width * 0.75))
    start = rotation - 90
    angles = [start + i * 360 / arms for i in range(arms)]

    for angle in angles:
        draw_line(draw, center, polar(center, angle, radius), color, width)
        for position, size in branches:
            base = polar(center, angle, radius * position)
            for side in (-1, 1):
                direction = angle + side * branch_angle
                length = radius * size
                if diamonds:
                    draw_diamond(draw, base, direction, length, color, thin, False)
                    continue
                draw_line(draw, base, polar(base, direction, length), color, thin)
                if sub:
                    joint = polar(base, direction, length * 0.55)
                    for turn in (-45, 45):
                        draw_line(
                            draw,
                            joint,
                            polar(joint, direction + turn, length * 0.3),
                            color,
                            max(1, width // 2),
                        )
        if tip:
            draw_tip(
                draw,
                polar(center, angle, radius),
                angle,
                radius * 0.16,
                tip,
                color,
                width,
            )

    if core:
        r = radius * core_size
        if core == "plate":
            draw_polygon(draw, center, r, arms, color, thin, rotation=start)
            draw_polygon(
                draw, center, r * 0.55, arms, color, thin, True, rotation=start
            )
        elif core == "hexagon":
            draw_polygon(
                draw, center, r, arms, color, thin, rotation=start + 180 / arms
            )
        elif core == "star":
            for angle in angles:
                draw_diamond(
                    draw, center, angle + 180 / arms, r * 1.3, color, thin, True
                )
        elif core == "rings":
            for part in (1.0, 0.45):
                draw_polygon(draw, center, r * part, arms, color, thin, rotation=start)


# Позначка "взяти значення зі стилю". None тут не підходить,
# бо для tip та core він означає "без прикраси".
FROM_STYLE = "from_style"


def create_snowflake(
    filename="snowflake.png",
    style="classic",
    radius=250,
    line_width=8,
    color="white",
    background="darkblue",
    arms=6,
    rotation=0,
    padding=40,
    seed=None,
    scale=4,
    branches=FROM_STYLE,
    branch_angle=FROM_STYLE,
    tip=FROM_STYLE,
    core=FROM_STYLE,
    core_size=FROM_STYLE,
    sub=FROM_STYLE,
    diamonds=FROM_STYLE,
):
    """Малює одну сніжинку та зберігає її у файл.

    Параметри файлу та полотна:
        filename (str): шлях для збереження. Для прозорого фону потрібен
            формат із прозорістю, наприклад PNG.
        background (str | tuple | None): колір фону, None - прозорий.
        padding (int): поля навколо сніжинки, px.
        scale (int): коефіцієнт згладжування: малюнок створюється у scale
            разів більшим, а потім зменшується.

    Загальний вигляд:
        style (str): "classic", "fern", "plate", "diamond", "star", "lace"
            або "random".
        radius (int): довжина променя, px.
        line_width (int): товщина головних ліній, px.
        color (str | tuple): колір сніжинки.
        arms (int): кількість променів.
        rotation (float): поворот за годинниковою стрілкою, градуси.
        seed (int | None): повторює той самий випадковий візерунок.
            Впливає лише на style="random".

    Деталі візерунка (за замовчуванням беруться зі стилю; якщо стиль
    значення не задає, діє типове з draw_snowflake):
        branches (tuple): пари (позиція, довжина) у частках радіуса,
            наприклад ((0.4, 0.3), (0.7, 0.2)).
        branch_angle (float): кут гілочок до променя, градуси.
        tip (str | None): кінчик променя: "fork", "diamond", "hexagon",
            "dot" або None.
        core (str | None): серединка: "plate", "hexagon", "star", "rings"
            або None.
        core_size (float): розмір серединки, частка радіуса.
        sub (bool): маленькі гілочки на гілочках.
        diamonds (bool): ромби замість гілочок.

    Повертає:
        PIL.Image.Image: готове зображення (також збережене у filename).

    Приклад:
        create_snowflake("a.png", style="lace", tip="dot", core=None)
    """
    if seed is not None:
        random.seed(seed)

    shape = style_params(style)
    overrides = {
        "branches": branches,
        "branch_angle": branch_angle,
        "tip": tip,
        "core": core,
        "core_size": core_size,
        "sub": sub,
        "diamonds": diamonds,
    }
    shape.update(
        {name: value for name, value in overrides.items() if value != FROM_STYLE}
    )

    side = math.ceil(2 * (radius * 1.2 + padding + line_width))
    img = Image.new("RGBA", (side * scale, side * scale), background or (0, 0, 0, 0))
    draw_snowflake(
        ImageDraw.Draw(img),
        (side * scale / 2,) * 2,
        radius * scale,
        color=color,
        width=line_width * scale,
        arms=arms,
        rotation=rotation,
        **shape,
    )
    img = img.resize((side, side), Image.LANCZOS)
    img.save(filename)
    return img


if __name__ == "__main__":
    create_snowflake("snowflake.png", style="diamond")
