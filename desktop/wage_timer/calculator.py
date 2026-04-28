"""纯计算逻辑：由月薪与工作时长推导每秒工资，便于单元测试。"""


def total_work_seconds(monthly_work_days: float, daily_work_hours: float) -> float:
    if monthly_work_days <= 0:
        raise ValueError("月度工作天数必须大于 0")
    if daily_work_hours <= 0:
        raise ValueError("每天工作小时数必须大于 0")
    return monthly_work_days * daily_work_hours * 3600.0


def wage_per_second(monthly_salary: float, monthly_work_days: float, daily_work_hours: float) -> float:
    if monthly_salary <= 0:
        raise ValueError("月度工资必须大于 0")
    seconds = total_work_seconds(monthly_work_days, daily_work_hours)
    return monthly_salary / seconds


def accumulated_amount(
    rate_per_second: float,
    elapsed_seconds: float,
) -> float:
    if rate_per_second < 0:
        raise ValueError("每秒工资金额不能为负")
    if elapsed_seconds < 0:
        raise ValueError("经过时间不能为负")
    return rate_per_second * elapsed_seconds
