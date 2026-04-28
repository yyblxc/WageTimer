/**
 * 工资计时器 Web UI（与桌面版行为一致）
 * @modification 2026-04-21
 */

import { wagePerSecond } from "./calculator.mjs";

function parsePositiveFloat(raw, label) {
    const s = String(raw).trim().replace(/,/g, "");
    if (!s) {
        throw new Error(`请填写${label}`);
    }
    const value = Number.parseFloat(s);
    if (Number.isNaN(value) || value <= 0) {
        throw new Error(`${label}必须大于 0`);
    }
    return value;
}

function applyParamsFromInputs() {
    const salary = parsePositiveFloat(document.getElementById("salary").value, "月度工资");
    const days = parsePositiveFloat(document.getElementById("days").value, "月度工作天数");
    const hours = parsePositiveFloat(document.getElementById("hours").value, "每天工作小时数");
    const rate = wagePerSecond(salary, days, hours);
    document.getElementById("rate").textContent = rate.toFixed(8);
    return rate;
}

let rate = null;
let running = false;
let segmentStartPerf = null;
let accumulatedBeforeSegment = 0.0;
let rafId = null;

function closeSegment() {
    if (segmentStartPerf === null || rate === null) {
        return;
    }
    const now = performance.now() / 1000.0;
    accumulatedBeforeSegment += rate * (now - segmentStartPerf);
    segmentStartPerf = null;
}

function tick() {
    if (!running || rate === null || segmentStartPerf === null) {
        return;
    }
    const now = performance.now() / 1000.0;
    const segment = rate * (now - segmentStartPerf);
    const total = accumulatedBeforeSegment + segment;
    document.getElementById("total").textContent = total.toFixed(6);
    rafId = window.requestAnimationFrame(tick);
}

function onStart() {
    if (running) {
        return;
    }
    try {
        rate = applyParamsFromInputs();
    } catch (e) {
        window.alert(e.message);
        return;
    }
    running = true;
    segmentStartPerf = performance.now() / 1000.0;
    if (rafId !== null) {
        window.cancelAnimationFrame(rafId);
    }
    rafId = window.requestAnimationFrame(tick);
}

function onPause() {
    if (!running) {
        return;
    }
    closeSegment();
    running = false;
    if (rafId !== null) {
        window.cancelAnimationFrame(rafId);
        rafId = null;
    }
}

function onReset() {
    onPause();
    accumulatedBeforeSegment = 0.0;
    segmentStartPerf = null;
    document.getElementById("total").textContent = "0.000000";
}

function main() {
    document.getElementById("btn-start").addEventListener("click", onStart);
    document.getElementById("btn-pause").addEventListener("click", onPause);
    document.getElementById("btn-reset").addEventListener("click", onReset);
}

document.addEventListener("DOMContentLoaded", main);
