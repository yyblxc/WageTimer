"""
工资计时器：根据月薪、月工作天数、日工作小时计算每秒工资，并按经过时间实时累计。
运行：python desktop_main.py
打包：Windows 双击 build_exe.bat → dist/WageTimer.exe；Mac 见 build_mac.sh / GitHub Actions。Web 版在 web/；Vercel 使用根目录 package.json + vercel.json 部署静态站点（勿将根目录 main.py 名改回，以免触发 Vercel Python 检测）
"""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk
import time

from wage_timer.calculator import wage_per_second


class WageTimerApp:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("工资计时器")
        self.root.minsize(420, 320)
        self.root.resizable(True, True)

        self._rate: float | None = None
        self._running = False
        self._segment_start_mono: float | None = None
        self._accumulated_before_segment: float = 0.0
        self._after_id: str | None = None

        self._build_ui()

    def _build_ui(self) -> None:
        pad = {"padx": 10, "pady": 6}
        frm = ttk.Frame(self.root, padding=12)
        frm.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frm, text="月度工资（元）").grid(row=0, column=0, sticky=tk.W, **pad)
        self.var_salary = tk.StringVar(value="")
        ttk.Entry(frm, textvariable=self.var_salary, width=18).grid(row=0, column=1, sticky=tk.W, **pad)

        ttk.Label(frm, text="月度工作天数").grid(row=1, column=0, sticky=tk.W, **pad)
        self.var_days = tk.StringVar(value="")
        ttk.Entry(frm, textvariable=self.var_days, width=18).grid(row=1, column=1, sticky=tk.W, **pad)

        ttk.Label(frm, text="每天工作小时数").grid(row=2, column=0, sticky=tk.W, **pad)
        self.var_hours = tk.StringVar(value="")
        ttk.Entry(frm, textvariable=self.var_hours, width=18).grid(row=2, column=1, sticky=tk.W, **pad)

        ttk.Separator(frm, orient=tk.HORIZONTAL).grid(row=3, column=0, columnspan=2, sticky=tk.EW, pady=8)

        ttk.Label(frm, text="每秒工资（元/秒）").grid(row=4, column=0, sticky=tk.W, **pad)
        self.var_rate = tk.StringVar(value="—")
        ttk.Label(frm, textvariable=self.var_rate, font=("Segoe UI", 11)).grid(
            row=4, column=1, sticky=tk.W, **pad
        )

        ttk.Label(frm, text="累计金额（元）").grid(row=5, column=0, sticky=tk.W, **pad)
        self.var_total = tk.StringVar(value="0.000000")
        ttk.Label(frm, textvariable=self.var_total, font=("Segoe UI", 14, "bold")).grid(
            row=5, column=1, sticky=tk.W, **pad
        )

        btn_row = ttk.Frame(frm)
        btn_row.grid(row=6, column=0, columnspan=2, pady=12)
        ttk.Button(btn_row, text="开始累计", command=self.on_start).pack(side=tk.LEFT, padx=4)
        ttk.Button(btn_row, text="暂停", command=self.on_pause).pack(side=tk.LEFT, padx=4)
        ttk.Button(btn_row, text="重置", command=self.on_reset).pack(side=tk.LEFT, padx=4)

        ttk.Label(
            frm,
            text="说明：月薪 ÷ (月工作天数 × 日小时 × 3600) = 每秒工资。「开始累计」会自动应用当前输入并计算每秒工资，然后按经过时间连续累计。",
            wraplength=400,
        ).grid(row=7, column=0, columnspan=2, sticky=tk.W, **pad)

        frm.columnconfigure(1, weight=1)

    def _parse_positive_float(self, raw: str, label: str) -> float:
        s = raw.strip().replace(",", "")
        if not s:
            raise ValueError(f"请填写{label}")
        value = float(s)
        if value <= 0:
            raise ValueError(f"{label}必须大于 0")
        return value

    def _apply_params_from_inputs(self) -> bool:
        """从输入框读取并计算每秒工资。成功返回 True，失败则弹窗并返回 False。"""
        try:
            salary = self._parse_positive_float(self.var_salary.get(), "月度工资")
            days = self._parse_positive_float(self.var_days.get(), "月度工作天数")
            hours = self._parse_positive_float(self.var_hours.get(), "每天工作小时数")
            rate = wage_per_second(salary, days, hours)
        except ValueError as e:
            messagebox.showerror("输入错误", str(e))
            return False

        self._rate = rate
        self.var_rate.set(f"{rate:.8f}")
        return True

    def on_start(self) -> None:
        if self._running:
            return
        if not self._apply_params_from_inputs():
            return
        self._running = True
        self._segment_start_mono = time.monotonic()
        self._schedule_tick()

    def on_pause(self) -> None:
        if not self._running:
            return
        self._close_segment()
        self._running = False
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
            self._after_id = None

    def on_reset(self) -> None:
        self.on_pause()
        self._accumulated_before_segment = 0.0
        self._segment_start_mono = None
        self.var_total.set("0.000000")

    def _close_segment(self) -> None:
        if self._segment_start_mono is None or self._rate is None:
            return
        now = time.monotonic()
        self._accumulated_before_segment += self._rate * (now - self._segment_start_mono)
        self._segment_start_mono = None

    def _schedule_tick(self) -> None:
        self._tick()
        self._after_id = self.root.after(100, self._schedule_tick)

    def _tick(self) -> None:
        if not self._running or self._rate is None:
            return
        if self._segment_start_mono is None:
            return
        now = time.monotonic()
        segment = self._rate * (now - self._segment_start_mono)
        total = self._accumulated_before_segment + segment
        self.var_total.set(f"{total:.6f}")

    def run(self) -> None:
        self.root.mainloop()


def main() -> None:
    app = WageTimerApp()
    app.run()


if __name__ == "__main__":
    main()
