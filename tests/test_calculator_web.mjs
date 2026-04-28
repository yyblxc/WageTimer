import assert from "node:assert/strict";
import { test } from "node:test";

import { accumulatedAmount, totalWorkSeconds, wagePerSecond } from "../web/calculator.mjs";

test("totalWorkSeconds", () => {
    assert.equal(totalWorkSeconds(22, 8), 22 * 8 * 3600);
});

test("wagePerSecond example", () => {
    const rate = wagePerSecond(8800, 22, 8);
    const expected = 8800 / (22 * 8 * 3600);
    assert.ok(Math.abs(rate - expected) < 1e-12);
});

test("wagePerSecond invalid", () => {
    assert.throws(() => wagePerSecond(0, 22, 8), /月度工资/);
    assert.throws(() => wagePerSecond(100, 0, 8), /月度工作天数/);
    assert.throws(() => wagePerSecond(100, 22, 0), /每天工作小时数/);
});

test("accumulatedAmount", () => {
    const r = wagePerSecond(9000, 30, 8);
    assert.ok(Math.abs(accumulatedAmount(r, 3600) - r * 3600) < 1e-9);
});
