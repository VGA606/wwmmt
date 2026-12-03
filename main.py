import flet as ft
import math

# ========== 段位数据（未做任何修改） ==========
AURA_DATA = [
    {"level": 1, "name": "闯入初段", "aura": "鹰1", "score": 200},
    {"level": 2, "name": "胜利初段", "aura": "鹰2", "score": 400},
    {"level": 3, "name": "钻研初段", "aura": "鹰3", "score": 600},
    {"level": 4, "name": "闯入二段", "aura": "蛇1", "score": 900},
    {"level": 5, "name": "胜利二段", "aura": "蛇2", "score": 1100},
    {"level": 6, "name": "钻研二段", "aura": "蛇3", "score": 1300},
    {"level": 7, "name": "闯入三段", "aura": "斗狗1", "score": 1600},
    {"level": 8, "name": "胜利三段", "aura": "斗狗2", "score": 1800},
    {"level": 9, "name": "钻研三段", "aura": "斗狗3", "score": 2000},
    {"level": 10, "name": "闯入四段", "aura": "豹1", "score": 2450},
    {"level": 11, "name": "胜利四段", "aura": "豹2", "score": 2700},
    {"level": 12, "name": "钻研四段", "aura": "豹3", "score": 2950},
    {"level": 13, "name": "闯入五段", "aura": "斗牛1", "score": 3400},
    {"level": 14, "name": "胜利五段", "aura": "斗牛2", "score": 3650},
    {"level": 15, "name": "钻研五段", "aura": "斗牛3", "score": 3900},
    {"level": 16, "name": "闯入六段", "aura": "大猩猩1", "score": 4500},
    {"level": 17, "name": "胜利六段", "aura": "大猩猩2", "score": 4800},
    {"level": 18, "name": "钻研六段", "aura": "大猩猩3", "score": 5100},
    {"level": 19, "name": "闯入七段", "aura": "狼1", "score": 6000},
    {"level": 20, "name": "胜利七段", "aura": "狼2", "score": 6400},
    {"level": 21, "name": "钻研七段", "aura": "狼3", "score": 6800},
    {"level": 22, "name": "闯入八段", "aura": "毛象1", "score": 8400},
    {"level": 23, "name": "胜利八段", "aura": "毛象2", "score": 9000},
    {"level": 24, "name": "钻研八段", "aura": "毛象3", "score": 9600},
    {"level": 25, "name": "闯入九段", "aura": "熊猫1", "score": 11900},
    {"level": 26, "name": "胜利九段", "aura": "熊猫2", "score": 12700},
    {"level": 27, "name": "钻研九段", "aura": "熊猫3", "score": 13500},
    {"level": 28, "name": "闯入十段", "aura": "狮子1", "score": 16500},
    {"level": 29, "name": "胜利十段", "aura": "狮子2", "score": 17500},
    {"level": 30, "name": "钻研十段", "aura": "狮子3", "score": 20000},
]

# ========== 颜色常量 ==========
PURPLE_BG = "#f3e5f5"
PURPLE_DARK = "#6a1b9a"
PURPLE_ACCENT = "#9b59b6"
RED_TEXT = "#e74c3c"
ORANGE_TEXT = "#e67e22"
CARD_BG = "#f8f4fc"


def main(page: ft.Page):
    # 基础页面设置：开启自适应、自动滚动、防止刘海屏遮挡
    page.title = "灵光段位 · 代练费计算器"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = PURPLE_BG
    page.padding = ft.Padding.all(16)
    page.scroll = ft.ScrollMode.AUTO
    page.adaptive = True

    # ---- 1. 当前分数与目标段位 ----
    current_score_var = ft.TextField(
        label="当前总分",
        value="1300",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.RIGHT,
        # 只允许输入纯数字
        input_filter=ft.InputFilter(allow=True, regex_string=r"^\d*$", replacement_string=""),
    )

    rank_dropdown = ft.Dropdown(
        label="选择目标段位",
        options=[
            ft.dropdown.Option(
                key=str(r["level"]),
                text=f"第{r['level']}段 · {r['name']}（{r['aura']}）— {r['score']:,}分",
            )
            for r in AURA_DATA
        ],
        value="21",  # 默认选中 钻研七段 6800分
    )

    # ---- 2. 得分规则与单价 ----
    first_var = ft.TextField(
        label="第一名得分", value="5",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.RIGHT, expand=True,
        input_filter=ft.InputFilter(allow=True, regex_string=r"^\d*$", replacement_string=""),
    )
    second_var = ft.TextField(
        label="第二名得分", value="3",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.RIGHT, expand=True,
        input_filter=ft.InputFilter(allow=True, regex_string=r"^\d*$", replacement_string=""),
    )
    third_var = ft.TextField(
        label="第三名得分", value="2",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.RIGHT, expand=True,
        input_filter=ft.InputFilter(allow=True, regex_string=r"^\d*$", replacement_string=""),
    )
    fourth_var = ft.TextField(
        label="第四名得分", value="1",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.RIGHT, expand=True,
        input_filter=ft.InputFilter(allow=True, regex_string=r"^\d*$", replacement_string=""),
    )

    price_var = ft.TextField(
        label="单价（元/局）", value="1.5",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.RIGHT,
        # 允许输入数字和小数点
        input_filter=ft.InputFilter(allow=True, regex_string=r"^\d*\.?\d*$", replacement_string=""),
    )

    # ---- 3. 结果展示区 ----
    calc_result = ft.Column(spacing=10)
    detail_text = ft.Text("", size=12, font_family="Consolas", color="#555555", selectable=True)

    result_container = ft.Container(
        content=ft.Column([
            ft.Text("📊 计算结果", size=16, weight=ft.FontWeight.BOLD, color=PURPLE_DARK),
            calc_result,
            ft.Divider(),
            detail_text,
        ]),
        padding=ft.Padding.all(16),
        bgcolor="white",
        border_radius=10,
        margin=ft.Margin(left=0, top=16, right=0, bottom=0),
    )

    # ---- 错误弹窗逻辑 ----
    def show_error(title, message):
        dlg = ft.AlertDialog(title=ft.Text(title), content=ft.Text(message))
        if hasattr(page, "open"):
            page.open(dlg)
        else:
            page.dialog = dlg
            dlg.open = True
            page.update()

    # ---- 核心计算逻辑 ----
    def calculate(e):
        try:
            # 安全处理输入，防崩溃
            current = int(current_score_var.value or 0)
            first_p = int(first_var.value or 1)
            second_p = int(second_var.value or 1)
            third_p = int(third_var.value or 1)
            fourth_p = int(fourth_var.value or 1)
            price = float(price_var.value or 0)
        except ValueError:
            return show_error("输入错误", "请输入有效的数字！")

        if current < 0:
            return show_error("输入错误", "当前分数不能为负数！")
        if any(v <= 0 for v in [first_p, second_p, third_p, fourth_p]):
            return show_error("输入错误", "每局得分必须大于 0！")
        if price < 0:
            return show_error("输入错误", "单价不能为负数！")

        try:
            level = int(rank_dropdown.value)
        except (TypeError, ValueError):
            return show_error("错误", "请选择目标段位！")

        target = next((r for r in AURA_DATA if r["level"] == level), None)
        if not target:
            return show_error("错误", "目标段位不存在！")

        # 核心差额计算
        diff = target["score"] - current
        calc_result.controls.clear()

        # 达成目标的情况
        if diff <= 0:
            calc_result.controls.append(
                ft.Text(
                    f"🎉 目标已达成！当前 {current:,} 分 ≥ 【{target['name']}】要求的 {target['score']:,} 分。",
                    color=RED_TEXT, weight=ft.FontWeight.BOLD,
                )
            )
            detail_text.value = ""
            page.update()
            return

        # 未达成目标：计算各名次所需
        rules = [
            ("🥇 全拿第一名", first_p),
            ("🥈 全拿第二名", second_p),
            ("🥉 全拿第三名", third_p),
            ("🏁 全拿第四名", fourth_p),
        ]

        header = ft.Text(
            f"距离【第{target['level']}段 · {target['name']}】（{target['score']:,}分）还差 {diff:,} 分",
            size=14, weight=ft.FontWeight.BOLD,
        )
        calc_result.controls.append(header)

        detail_lines = [
            f"目标分数：{target['score']:,}",
            f"当前分数：{current:,}",
            f"差额：{target['score']:,} - {current:,} = {diff:,} 分",
            f"单价：¥{price} 元/局",
            "-" * 32,
        ]

        # 生成卡片式结果
        for name, score in rules:
            games = math.ceil(diff / score)
            cost = games * price

            detail_lines.append(
                f"{name}：{diff:,} ÷ {score} = {diff / score:.2f} → 向上取整 {games} 局 × ¥{price} = ¥{cost:,.2f}"
            )

            calc_result.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Text(name, size=14, weight=ft.FontWeight.BOLD, color=PURPLE_DARK),
                        ft.Row(
                            [
                                ft.Text(f"{games} 局", size=16, weight=ft.FontWeight.BOLD),
                                ft.Text(f"¥ {cost:,.2f}", size=16, weight=ft.FontWeight.BOLD, color=ORANGE_TEXT),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                    ]),
                    bgcolor=CARD_BG,
                    border_radius=8,
                    padding=ft.Padding.all(12),
                )
            )

        detail_text.value = "\n".join(detail_lines)
        page.update()

    # ---- 组装 UI ----
    # 使用 SafeArea 防止手机顶部状态栏（时间、电量）遮挡内容
    page.add(
        ft.SafeArea(
            content=ft.Column(
                controls=[
                    ft.Text("🎯 1. 当前分数与目标", size=16, weight=ft.FontWeight.BOLD, color=PURPLE_DARK),
                    current_score_var,
                    rank_dropdown,

                    ft.Container(
                        content=ft.Text("⚙️ 2. 每局得分与单价", size=16, weight=ft.FontWeight.BOLD, color=PURPLE_DARK),
                        margin=ft.Margin(left=0, top=16, right=0, bottom=0),
                    ),
                    ft.Row([first_var, second_var], spacing=10),
                    ft.Row([third_var, fourth_var], spacing=10),
                    price_var,

                    ft.Container(
                        content=ft.Button(
                            "🚀 计算所需局数与代练费",
                            on_click=calculate,
                            style=ft.ButtonStyle(bgcolor=PURPLE_ACCENT, color="white"),
                            height=50,
                        ),
                        margin=ft.Margin(left=0, top=16, right=0, bottom=0),
                    ),

                    result_container
                ]
            )
        )
    )


if __name__ == "__main__":
    # Flet 1.0+ 官方推荐启动方式
    ft.run(main)