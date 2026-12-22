"use strict";
// Replay only the synthetic, precomputed Python events. No network requests.
const el = id => document.getElementById(id);
const frames = [41, 42, 43, 44];
const controls = document.querySelectorAll("[data-case]");
let sequence = REPLAYS.swapped;
let pointer = sequence.length;
let timer;
const description = {
  ordered: "두 경로의 도착 순서가 같아 두 방식 모두 4건을 정확히 연결했습니다.",
  swapped: "42번이 41번보다, 44번이 43번보다 먼저 도착했습니다. 도착 순서로는 네 건 모두 잘못 연결되지만 프레임 번호로는 네 건 모두 일치합니다.",
  missing: "42번 메타데이터가 도착하지 않았습니다. 번호로 연결하면 42번만 대기 시간이 지나고 43번과 44번은 올바른 영상과 연결됩니다."
};
let scenario = "swapped";
function element(tag, text, css) {
  const node = document.createElement(tag);
  node.textContent = text;
  if (css) node.className = css;
  return node;
}
function track(id, events) {
  const arrivals = events.filter(e => e.action === id);
  el(id).replaceChildren(...frames.map((_, i) => {
    const e = arrivals[i];
    const cell = element("div", e ? "#" + e.frame : "—", e ? "cell" : "cell empty");
    if (e) cell.append(element("small", e.ms + " ms"));
    return cell;
  }));
}
function pairs(id, step) {
  el(id).replaceChildren(...frames.map(frame => {
    const pair = step[id].find(row => row[1] === frame);
    const expired = id === "matched" && step.expired.some(row => row[1] === frame);
    const row = element("div", "", "row");
    row.append(element("span", "#" + frame + " ↔ " + (pair ? "#" + pair[2] : "—")));
    if (pair) {
      const correct = pair[2] === frame;
      row.append(element("b", correct ? "일치" : "불일치", correct ? "" : "bad"));
    } else {
      row.append(element("b", expired ? "만료" : pointer === sequence.length ? "미연결" : "대기", "wait"));
    }
    return row;
  }));
}
function draw() {
  const events = sequence.slice(0, pointer);
  const step = events.at(-1) || {ms: 0, fifo: [], matched: [], expired: []};
  el("step").max = sequence.length;
  el("step").value = pointer;
  el("clock").textContent = pointer + "/" + sequence.length + " · " + step.ms + " ms";
  track("video", events);
  track("meta", events);
  pairs("fifo", step);
  pairs("matched", step);
  const action = {video:"영상 도착", meta:"메타데이터 도착", expired:"대기 시간 만료"};
  el("insight").textContent = pointer === sequence.length ? description[scenario]
    : pointer === 0 ? "재생하거나 슬라이더를 움직여 수신 순서를 확인하세요."
    : step.frame + "번 " + action[step.action] + "  ·  번호로 연결된 프레임 " + step.matched.length + "개";
  el("play").textContent = timer ? "일시 정지" : pointer === sequence.length ? "처음부터 재생" : "재생";
}
function stop() {
  clearInterval(timer);
  timer = undefined;
}
controls.forEach(button => button.addEventListener("click", () => {
  stop();
  controls.forEach(other => other.setAttribute("aria-pressed", String(button === other)));
  scenario = button.dataset.case;
  sequence = REPLAYS[scenario];
  pointer = sequence.length;
  draw();
}));
el("step").addEventListener("input", event => {
  stop();
  pointer = Number(event.target.value);
  draw();
});
el("play").addEventListener("click", () => {
  if (timer) {
    stop();
  } else {
    if (pointer === sequence.length) pointer = 0;
    timer = setInterval(() => {
      pointer++;
      if (pointer >= sequence.length) stop();
      draw();
    }, 700);
  }
  draw();
});
draw();
