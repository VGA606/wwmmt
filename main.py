import flet as ft

# ========== 段位数据（完整30段） ==========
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

# ========== 主应用 ==========
class AuraCalculatorApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "🌟 灵光 (Aura Motif) 段位与花费计算器"
        self.page.bgcolor = PURPLE_BG
        self.page.scroll = ft.ScrollMode.AUTO
        self.page.padding = ft.Padding(left=20, top=20, right=20, bottom=20)

        # 预先声明实例属性，消除 PyCharm 警告（不影响运行）
        self.triple_var = None
        self.double_var = None
        self.single_var = None
        self.plain_var = None
        self.first_var = None
        self.second_var = None
        self.third_var = None
        self.fourth_var = None
        self.price_var = None
        self.rank_dropdown = None
        self.score_label = None
        self.rank_label = None
        self.detail_text = None
        self.result_container = None
        self.calc_result = None

        self.build_ui()

    def build_ui(self):
        # ---- 输入控件 ----
        self.triple_var = ft.TextField(label="三颗星 (5分)", value="0", width=150)
        self.double_var = ft.TextField(label="两颗星 (3分)", value="0", width=150)
        self.single_var = ft.TextField(label="一颗星 (2分)", value="0", width=150)
        self.plain_var = ft.TextField(label="无星 (1分)", value="0", width=150)

        self.first_var = ft.TextField(label="第一名得分", value="5", width=130)
        self.second_var = ft.TextField(label="第二名得分", value="3", width=130)
        self.third_var = ft.TextField(label="第三名得分", value="2", width=130)
        self.fourth_var = ft.TextField(label="第四名得分", value="1", width=130)
        self.price_var = ft.TextField(label="每局单价 (元)", value="0.25", width=150)

        # 目标段位下拉框（默认选中第2段，保证存在）
        self.rank_dropdown = ft.Dropdown(
            label="选择目标段位",
            options=[ft.dropdown.Option(f"第{r['level']}段 - {r['name']}({r['aura']}) - {r['score']:,}分") for r in AURA_DATA],
            value="第2段 - 胜利初段(鹰2) - 400分",
            width=400
        )

        # ---- 结果区 ----
        self.score_label = ft.Text("", size=16, weight=ft.FontWeight.BOLD)
        self.rank_label = ft.Text("", size=14, color=PURPLE_DARK)
        self.detail_text = ft.Text("", size=12, font_family="Consolas")

        self.result_container = ft.Column(visible=False, controls=[
            self.score_label,
            self.rank_label,
            ft.Divider(),
            self.detail_text
        ])

        self.calc_result = ft.Column()

        # ---- 布局 ----
        self.page.add(
            ft.Text("🏅 1. 输入当前奖牌数", size=16, weight=ft.FontWeight.BOLD, color=PURPLE_DARK),
            ft.Row([self.triple_var, self.double_var]),
            ft.Row([self.single_var, self.plain_var]),

            ft.Text("🎯 2. 选择目标段位", size=16, weight=ft.FontWeight.BOLD, color=PURPLE_DARK,
                    margin=ft.Margin(left=0, top=20, right=0, bottom=0)),
            self.rank_dropdown,

            ft.Text("💰 3. 设定得分规则与货币", size=16, weight=ft.FontWeight.BOLD, color=PURPLE_DARK,
                    margin=ft.Margin(left=0, top=20, right=0, bottom=0)),
            ft.Row([self.first_var, self.second_var]),
            ft.Row([self.third_var, self.fourth_var]),
            ft.Row([self.price_var]),

            # Flet 1.x 按钮：必须用 style 设置颜色
            ft.Button(
                "🚀 计算所需局数与花费",
                on_click=self.calculate,
                style=ft.ButtonStyle(
                    bgcolor=PURPLE_ACCENT,
                    color="white",
                ),
                height=50
            ),

            # 结果卡片（用 Container 模拟 Card，避免 Card 参数不兼容）
            ft.Container(
                content=ft.Column([
                    ft.Text("📊 计算结果", size=16, weight=ft.FontWeight.BOLD, color=PURPLE_DARK),
                    self.calc_result,
                    self.result_container
                ]),
                padding=ft.Padding.all(20),
                bgcolor="white",
                border_radius=8,
                margin=ft.Margin(left=0, top=20, right=0, bottom=0)
            )
        )

    def calculate(self, e):
        try:
            triple = int(self.triple_var.value or 0)
            double = int(self.double_var.value or 0)
            single = int(self.single_var.value or 0)
            plain = int(self.plain_var.value or 0)

            first_p = int(self.first_var.value or 1)
            second_p = int(self.second_var.value or 1)
            third_p = int(self.third_var.value or 1)
            fourth_p = int(self.fourth_var.value or 1)
            price = float(self.price_var.value or 0)

            if any(v < 0 for v in [triple, double, single, plain, price]):
                return self.show_error("错误", "奖牌数和单价不能为负数！")
            if any(v <= 0 for v in [first_p, second_p, third_p, fourth_p]):
                return self.show_error("错误", "每局得分必须大于0！")

            if not self.rank_dropdown.value:
                return self.show_error("错误", "请选择目标段位！")

            level_str = self.rank_dropdown.value.split("第")[1].split("段")[0]
            target = next((r for r in AURA_DATA if r["level"] == int(level_str)), None)
        except ValueError:
            return self.show_error("错误", "请输入有效的数字！")

        total = triple * 5 + double * 3 + single * 2 + plain * 1
        cur = next((r for r in reversed(AURA_DATA) if total >= r["score"]), None)

        self.score_label.value = f"当前总分数: {total:,} 分"
        self.rank_label.value = f"当前段位: 第{cur['level']}段 - {cur['name']}({cur['aura']})" if cur else "当前段位: 暂无段位 (0段)"

        self.calc_result.controls.clear()
        diff = target["score"] - total

        if diff <= 0:
            self.calc_result.controls.append(
                ft.Text(f"🎉 目标达成！超过目标段位【第{target['level']}段 - {target['name']}】。",
                        color=RED_TEXT, weight=ft.FontWeight.BOLD)
            )
        else:
            g1 = -(-diff // first_p)
            g2 = -(-diff // second_p)
            g3 = -(-diff // third_p)
            g4 = -(-diff // fourth_p)

            self.calc_result.controls.append(
                ft.Text(f"距离目标【第{target['level']}段 - {target['name']}】还差 {diff:,} 分", size=15))

            rows = [
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text("🥇 第一名")),
                    ft.DataCell(ft.Text(f"{g1} 局", weight=ft.FontWeight.BOLD)),
                    ft.DataCell(ft.Text(f"¥ {g1 * price:,.2f}", color=ORANGE_TEXT, weight=ft.FontWeight.BOLD)),
                ]),
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text("🥈 第二名")),
                    ft.DataCell(ft.Text(f"{g2} 局", weight=ft.FontWeight.BOLD)),
                    ft.DataCell(ft.Text(f"¥ {g2 * price:,.2f}", color=ORANGE_TEXT, weight=ft.FontWeight.BOLD)),
                ]),
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text("🥉 第三名")),
                    ft.DataCell(ft.Text(f"{g3} 局", weight=ft.FontWeight.BOLD)),
                    ft.DataCell(ft.Text(f"¥ {g3 * price:,.2f}", color=ORANGE_TEXT, weight=ft.FontWeight.BOLD)),
                ]),
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text("🏁 第四名")),
                    ft.DataCell(ft.Text(f"{g4} 局", weight=ft.FontWeight.BOLD)),
                    ft.DataCell(ft.Text(f"¥ {g4 * price:,.2f}", color=ORANGE_TEXT, weight=ft.FontWeight.BOLD)),
                ]),
            ]
            self.calc_result.controls.append(
                ft.DataTable(
                    columns=[
                        ft.DataColumn(ft.Text("名次")),
                        ft.DataColumn(ft.Text("需要局数")),
                        ft.DataColumn(ft.Text("预计花费"))
                    ],
                    rows=rows
                )
            )

            self.detail_text.value = (
                f"📝 计算过程 (单价 {price} 元/局)：\n缺少 {diff:,} 分\n"
                f"第一名：{diff:,} ÷ {first_p} = {diff / first_p:.2f} 局 (取整 {g1}) → {g1 * price:,.2f} 元\n"
                f"第二名：{diff:,} ÷ {second_p} = {diff / second_p:.2f} 局 (取整 {g2}) → {g2 * price:,.2f} 元\n"
                f"第三名：{diff:,} ÷ {third_p} = {diff / third_p:.2f} 局 (取整 {g3}) → {g3 * price:,.2f} 元\n"
                f"第四名：{diff:,} ÷ {fourth_p} = {diff / fourth_p:.2f} 局 (取整 {g4}) → {g4 * price:,.2f} 元"
            )

        self.result_container.visible = True
        self.page.update()

    def show_error(self, title, message):
        dlg = ft.AlertDialog(
            title=ft.Text(title),
            content=ft.Text(message),
            actions=[
                ft.Button("确定", on_click=lambda e: self._close_dialog(dlg))
            ]
        )
        self._open_dialog(dlg)

    def _open_dialog(self, dlg):
        """兼容新旧版 Flet 的弹窗打开方式"""
        if hasattr(self.page, 'open'):
            self.page.open(dlg)
        else:
            self.page.dialog = dlg
            dlg.open = True
            self.page.update()

    def _close_dialog(self, dlg):
        """兼容新旧版 Flet 的弹窗关闭方式"""
        if hasattr(self.page, 'close'):
            self.page.close(dlg)
        else:
            dlg.open = False
            self.page.update()


if __name__ == "__main__":
    if hasattr(ft, "run"):
        ft.run(AuraCalculatorApp)  # 适配新版 Flet 1.x
    else:
        ft.app(target=AuraCalculatorApp)  # 适配旧版 Flet 0.x