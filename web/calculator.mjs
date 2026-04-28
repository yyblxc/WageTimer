/**
 * 与 Python wage_timer.calculator 相同公式。
 * @modification 2026-04-21
 */

export function totalWorkSeconds(monthlyWorkDays, dailyWorkHours) {
    if (monthlyWorkDays <= 0) {
        throw new Error("月度工作天数必须大于 0");
    }
    if (dailyWorkHours <= 0) {
        throw new Error("每天工作小时数必须大于 0");
    }
    return monthlyWorkDays * dailyWorkHours * 3600.0;
}

export function wagePerSecond(monthlySalary, monthlyWorkDays, dailyWorkHours) {
    if (monthlySalary <= 0) {
        throw new Error("月度工资必须大于 0");
    }
    const seconds = totalWorkSeconds(monthlyWorkDays, dailyWorkHours);
    return monthlySalary / seconds;
}

export function accumulatedAmount(ratePerSecond, elapsedSeconds) {
    if (ratePerSecond < 0) {
        throw new Error("每秒工资金额不能为负");
    }
    if (elapsedSeconds < 0) {
        throw new Error("经过时间不能为负");
    }
    return ratePerSecond * elapsedSeconds;
}
