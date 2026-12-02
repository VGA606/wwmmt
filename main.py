import tkinter as tk
from tkinter import ttk, messagebox

# ========== 段位数据 ==========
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

# ========== 字体 ==========
FN_TITLE = ("微软雅黑", 16, "bold")
FN_SEC = ("微软雅黑", 13, "bold")
FN_NORM = ("微软雅黑", 12)
FN_BOLD = ("微软雅黑", 12, "bold")
FN_BIG = ("微软雅黑", 18, "bold")
FN_MONO = ("Consolas", 12)

# ========== 主应用 ==========
class AuraCalculatorApp:
    def __init__(self, master):
        self.master = master
        self.master.title("🌟 灵光 (Aura Motif) 段位与花费计算器")
        self.master.geometry("800x900")
        self.master.configure(bg="#f3e5f5")
        self.master.resizable(True, True)

        self._build_scrollable_canvas()
        self._build_variables()
        self._build_ui()
        self._bind_mousewheel()

    # ---------- 滚动架构 ----------
    def _build_scrollable_canvas(self):
        self.canvas = tk.Canvas(self.master, bg="#f3e5f5", highlightthickness=0)
        self.v_scroll = ttk.Scrollbar(self.master, orient="vertical", command=self.canvas.yview)
        self.content = tk.Frame(self.canvas, bg="#f3e5f5")

        self.content.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig(self._cw, width=e.width))
        self._cw = self.canvas.create_window((0, 0), window=self.content, anchor="nw")
        self.canvas.configure(yscrollcommand=self.v_scroll.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.v_scroll.pack(side="right", fill="y")

    def _on_canvas_scroll(self, event):
        """整体画布滚动（鼠标不在子滚动控件上时）"""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        return "break"

    def _on_sub_scroll(self, event):
        """子控件自己滚动，阻止事件冒泡到整体画布"""
        return "break"

    def _bind_mousewheel(self):
        """只在画布空白区绑定整体滚动；子控件单独绑定拦截"""
        self.canvas.bind("<MouseWheel>", self._on_canvas_scroll)

    # ---------- 变量 ----------
    def _build_variables(self):
        self.triple_var = tk.StringVar()
        self.double_var = tk.StringVar()
        self.single_var = tk.StringVar()
        self.plain_var = tk.StringVar()
        self.first_var = tk.StringVar(value="5")
        self.second_var = tk.StringVar(value="3")
        self.third_var = tk.StringVar(value="2")
        self.fourth_var = tk.StringVar(value="1")
        self.price_var = tk.StringVar(value="0.25")

    # ---------- 快捷建字段 ----------
    def _add_field(self, row, col, label_text, var, width=14):
        tk.Label(self.content, text=label_text, font=FN_NORM, bg="#f3e5f5").grid(
            row=row, column=col, padx=25, pady=8, sticky="w")
        tk.Entry(self.content, textvariable=var, width=width, font=FN_NORM, bd=2, relief="groove").grid(
            row=row, column=col + 1, padx=10, pady=8)

    # ---------- UI ----------
    def _build_ui(self):
        # 1. 奖牌
        tk.Label(self.content, text="🏅 1. 输入当前奖牌数", font=FN_SEC, bg="#f3e5f5", fg="#6a1b9a").grid(
            row=0, column=0, columnspan=4, sticky="w", padx=25, pady=(20, 10))
        self._add_field(1, 0, "三颗星 (5分):", self.triple_var)
        self._add_field(1, 2, "两颗星 (3分):", self.double_var)
        self._add_field(2, 0, "一颗星 (2分):", self.single_var)
        self._add_field(2, 2, "无星 (1分):", self.plain_var)

        # 2. 目标段位（独立滚动，不影响整体）
        tk.Label(self.content, text="🎯 2. 选择目标段位", font=FN_SEC, bg="#f3e5f5", fg="#6a1b9a").grid(
            row=3, column=0, columnspan=4, sticky="w", padx=25, pady=(20, 10))

        rank_frame = tk.Frame(self.content, bg="#f3e5f5")
        rank_frame.grid(row=4, column=0, columnspan=4, padx=25, pady=10, sticky="ew")

        self.rank_listbox = tk.Listbox(rank_frame, height=10, font=FN_NORM, bd=3, relief="groove",
                                       selectbackground="#ce93d8", selectforeground="white")
        for r in AURA_DATA:
            self.rank_listbox.insert(tk.END, f"第{r['level']}段 - {r['name']}({r['aura']}) - {r['score']:,}分")
        self.rank_listbox.selection_set(29)
        self.rank_listbox.pack(side="left", fill="both", expand=True)

        rank_scroll = ttk.Scrollbar(rank_frame, orient="vertical", command=self.rank_listbox.yview)
        rank_scroll.pack(side="right", fill="y")
        self.rank_listbox.configure(yscrollcommand=rank_scroll.set)

        # ★ 关键：段位框自己处理滚轮，不传给整体
        self.rank_listbox.bind("<MouseWheel>", lambda e: (self.rank_listbox.yview_scroll(int(-1*(e.delta/120)), "units"), "break")[0])

        # 3. 得分规则
        tk.Label(self.content, text="💰 3. 设定得分规则与货币", font=FN_SEC, bg="#f3e5f5", fg="#6a1b9a").grid(
            row=5, column=0, columnspan=4, sticky="w", padx=25, pady=(20, 10))
        self._add_field(6, 0, "第一名得分:", self.first_var, 12)
        self._add_field(6, 2, "第二名得分:", self.second_var, 12)
        self._add_field(7, 0, "第三名得分:", self.third_var, 12)
        self._add_field(7, 2, "第四名得分:", self.fourth_var, 12)
        self._add_field(8, 0, "每局单价 (元):", self.price_var, 14)

        # 4. 按钮
        tk.Button(self.content, text="🚀 计算所需局数与花费", command=self.calculate,
                  bg="#9b59b6", fg="white", font=FN_BOLD, height=2, bd=0, cursor="hand2",
                  activebackground="#8e44ad").grid(row=9, column=0, columnspan=4, padx=25, pady=25, sticky="ew")

        # 5. 结果区
        self.result_frame = tk.LabelFrame(self.content, text="📊 计算结果", font=FN_SEC,
                                          bg="#f9f2fb", fg="#6a1b9a", bd=3, relief="groove", padx=20, pady=15)
        self.result_frame.grid(row=10, column=0, columnspan=4, padx=25, pady=(10, 25), sticky="ew")

        self.score_label = tk.Label(self.result_frame, text="", font=FN_BIG, fg="#e74c3c", bg="#f9f2fb")
        self.score_label.pack(pady=(5, 5))
        self.rank_label = tk.Label(self.result_frame, text="", font=("微软雅黑", 14, "bold"), fg="#8e44ad", bg="#f9f2fb")
        self.rank_label.pack(pady=(0, 10))

        self.detail_text = tk.Text(self.result_frame, height=14, width=80, font=FN_MONO,
                                   wrap="word", bd=2, relief="groove", bg="white")
        self.detail_text.pack(fill="both", expand=True)

        # ★ 结果文本框也独立滚动
        self.detail_text.bind("<MouseWheel>", lambda e: (self.detail_text.yview_scroll(int(-1*(e.delta/120)), "units"), "break")[0])

    # ---------- 计算 ----------
    def calculate(self):
        try:
            triple = int(self.triple_var.get() or 0)
            double = int(self.double_var.get() or 0)
            single = int(self.single_var.get() or 0)
            plain = int(self.plain_var.get() or 0)
            first_p = int(self.first_var.get() or 1)
            second_p = int(self.second_var.get() or 1)
            third_p = int(self.third_var.get() or 1)
            fourth_p = int(self.fourth_var.get() or 1)
            price = float(self.price_var.get() or 0)

            if any(v < 0 for v in [triple, double, single, plain, price]):
                return messagebox.showerror("错误", "奖牌数和单价不能为负数！")
            if any(v <= 0 for v in [first_p, second_p, third_p, fourth_p]):
                return messagebox.showerror("错误", "每局得分必须大于0！")

            sel = self.rank_listbox.curselection()
            if not sel:
                return messagebox.showerror("错误", "请选择目标段位！")
            target = next(r for r in AURA_DATA if r["level"] == sel[0] + 1)
        except ValueError:
            return messagebox.showerror("错误", "请输入有效的数字！")

        total = triple * 5 + double * 3 + single * 2 + plain * 1
        cur = next((r for r in reversed(AURA_DATA) if total >= r["score"]), None)

        self.score_label.config(text=f"当前总分数: {total:,} 分")
        self.rank_label.config(text=f"当前段位: 第{cur['level']}段 - {cur['name']}({cur['aura']})" if cur else "当前段位: 暂无段位 (0段)")

        self.detail_text.delete("1.0", tk.END)
        diff = target["score"] - total

        if diff <= 0:
            self.detail_text.insert(tk.END, f"🎉 目标达成！你已超过目标段位【第{target['level']}段 - {target['name']}】。\n当前 {total:,} 分 ≥ 目标 {target['score']:,} 分。")
        else:
            g1 = -(-diff // first_p)
            g2 = -(-diff // second_p)
            g3 = -(-diff // third_p)
            g4 = -(-diff // fourth_p)
            out = f"距离目标【第{target['level']}段 - {target['name']}】还差 {diff:,} 分\n\n"
            out += f"{'名次':<14}{'单局得分':<10}{'需要局数':<10}{'预计花费(元)'}\n{'─'*50}\n"
            out += f"{'🥇 第一名':<14}{first_p:<10}{g1:<10}¥ {g1*price:,.2f}\n"
            out += f"{'🥈 第二名':<14}{second_p:<10}{g2:<10}¥ {g2*price:,.2f}\n"
            out += f"{'🥉 第三名':<14}{third_p:<10}{g3:<10}¥ {g3*price:,.2f}\n"
            out += f"{'🏁 第四名':<14}{fourth_p:<10}{g4:<10}¥ {g4*price:,.2f}\n"
            out += f"\n📝 计算过程 (单价 {price} 元/局)：\n缺少 {diff:,} 分\n"
            out += f"第一名：{diff:,}÷{first_p}={diff/first_p:.2f}局(取整{g1})→{g1*price:,.2f}元\n"
            out += f"第二名：{diff:,}÷{second_p}={diff/second_p:.2f}局(取整{g2})→{g2*price:,.2f}元\n"
            out += f"第三名：{diff:,}÷{third_p}={diff/third_p:.2f}局(取整{g3})→{g3*price:,.2f}元\n"
            out += f"第四名：{diff:,}÷{fourth_p}={diff/fourth_p:.2f}局(取整{g4})→{g4*price:,.2f}元\n"
            self.detail_text.insert(tk.END, out)

        # 刷新滚动区域并滚到结果
        self.content.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        self.canvas.yview_moveto(1.0)


if __name__ == "__main__":
    app_root = tk.Tk()
    AuraCalculatorApp(app_root)
    app_root.mainloop()