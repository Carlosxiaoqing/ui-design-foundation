"use strict";
const $ = selector => document.querySelector(selector);
const all = selector => Array.from(document.querySelectorAll(selector));
const sections = all("section");
const pad = n => String(n).padStart(2, "0");
function button(text, action) {
  const b = document.createElement("button");
  b.type = "button";
  b.textContent = text;
  b.onclick = action;
  return b;
}
sections.forEach((section, i) => {
  const a = document.createElement("a");
  a.href = "#" + section.id;
  const num = document.createElement("small");
  num.textContent = pad(i + 1);
  a.append(num, section.dataset.title);
  $("nav").append(a);
});
function show() {
  const current = sections.find(s => "#" + s.id === location.hash) || sections[0];
  const index = sections.indexOf(current);
  sections.forEach(s => { s.hidden = s !== current; });
  all("nav a").forEach((a, i) => {
    if (index === i) {
      a.setAttribute("aria-current", "page");
      a.parentNode.scrollLeft = a.offsetLeft - a.parentNode.offsetLeft - 12;
      const rail = $("aside");
      if (rail.scrollHeight > rail.clientHeight) {
        rail.scrollTop = a.offsetTop - rail.clientHeight / 2;
      }
    } else a.removeAttribute("aria-current");
  });
  $("#counter").textContent = pad(index + 1) + " / " + pad(sections.length);
  $("h1").textContent = current.dataset.title;
  $("#intro").textContent = current.dataset.intro;
  $("#check").textContent = current.dataset.check;
  window.scrollTo(0, 0);
}
window.addEventListener("hashchange", () => {
  show();
  $("h1").focus({preventScroll:true});
});
show();
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
function syncMotion() {
  $("#reduce").checked = reduced.matches;
  $("#reduce").disabled = reduced.matches;
  document.body.classList.toggle("reduce", reduced.matches);
}
syncMotion();
reduced.addEventListener("change", syncMotion);
$("#reduce").onchange = e => document.body.classList.toggle("reduce", e.target.checked);
$("#reset").onclick = () => {
  if (location.hash === "#theme") {
    try { localStorage.removeItem("uidf-demo-theme"); } catch {}
  }
  location.reload();
};

// Only metadata is read. A removed row can never receive a stale result.
let files = [], generating = false, generationTimer;
function drawFiles(message = "") {
  const list = $("#files");
  const hadFocus = list.contains(document.activeElement);
  list.replaceChildren();
  for (const file of files) {
    const li = document.createElement("li");
    const name = document.createElement("span");
    const status = document.createElement("span");
    name.textContent = file.name;
    status.textContent = file.state;
    if (file.state !== "已就绪") status.className = "error";
    li.append(name, status);
    if (file.state === "网络失败") {
      li.append(button("重试", () => {
        file.state = "传输中";
        drawFiles();
        setTimeout(() => {
          if (!files.includes(file)) return;
          file.state = "已就绪";
          drawFiles();
        }, 500);
      }));
    }
    li.append(button("移除", () => {
      files = files.filter(item => item !== file);
      drawFiles();
    }));
    list.append(li);
  }
  const missing = files.filter(f => f.state !== "已就绪").length;
  $("#queue").textContent = message || (missing ? missing + " 项未就绪" : files.length + " 项可用");
  $("#run").disabled = !files.length || missing > 0;
  $("#run").textContent = generating ? "停止生成" : "生成摘要";
  all("#files button, #sample, .drop input").forEach(b => { b.disabled = generating; });
  if (hadFocus) $(".drop input").focus();
}
function accept(batch) {
  if (generating) return;
  for (const f of batch) {
    const state = !/\.(pdf|txt)$/i.test(f.name) ? "格式不符" :
      f.size > 5 * 1024 * 1024 ? "超过 5 MB" : "已就绪";
    files.push({name:f.name, state});
  }
  drawFiles();
}
$(".drop input").onchange = e => {
  accept(e.target.files);
  e.target.value = "";
};
const drop = $(".drop");
drop.ondragover = e => {
  e.preventDefault();
  if (!generating) drop.classList.add("over");
};
drop.ondragleave = () => drop.classList.remove("over");
drop.ondrop = e => {
  e.preventDefault();
  drop.classList.remove("over");
  accept(e.dataTransfer.files);
};
document.addEventListener("dragover", e => e.preventDefault());
document.addEventListener("drop", e => e.preventDefault());
$("#sample").onclick = () => {
  files = [{name:"周报.pdf", state:"已就绪"}, {name:"笔记.txt", state:"网络失败"},
           {name:"图册.pdf", state:"超过 5 MB"}];
  drawFiles();
};
$("#run").onclick = () => {
  if (generating) {
    clearTimeout(generationTimer);
    generating = false;
    drawFiles("已停止，附件已保留");
    return;
  }
  generating = true;
  drawFiles("正在生成示例摘要…");
  generationTimer = setTimeout(() => {
    generating = false;
    drawFiles("模拟完成，已处理 " + files.length + " 个附件");
  }, 2500);
};
drawFiles();

let requests = 0, waiting = false, pending = false;
const saveStatus = message => { $("#submit p").textContent = message + " · 请求数 " + requests; };
saveStatus("等待提交");
$("#save").onsubmit = e => {
  e.preventDefault();
  if (waiting) return;
  const b = $("#save button");
  if (pending) {
    pending = false;
    $("#save input").readOnly = $("#save select").disabled = false;
    saveStatus("原请求已保存");
    b.textContent = "保存报告";
    return;
  }
  waiting = true;
  requests++;
  const response = $("#save select").value;
  b.textContent = "保存中…";
  b.setAttribute("aria-disabled", "true");
  $("#save input").readOnly = $("#save select").disabled = true;
  saveStatus("正在提交");
  setTimeout(() => {
    waiting = false;
    pending = response === "响应超时";
    $("#save input").readOnly = $("#save select").disabled = pending;
    b.removeAttribute("aria-disabled");
    b.textContent = pending ? "核对结果" : "保存报告";
    saveStatus(pending ? "结果未知" : response === "成功" ? "已保存" : "未保存，请重试");
  }, 650);
};

// The chart and table share a single array, including a genuine missing value.
const values = [95,153,0,null,127,115,186];
const plot = $("#plot");
function svg(tag, attrs, parent = plot) {
  const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [key, value] of Object.entries(attrs)) el.setAttribute(key, value);
  parent.append(el);
  return el;
}
const x = i => 10 + i * 55;
const guide = svg("line", {y1:4, y2:138, stroke:"#7e739e", "stroke-dasharray":"3 3"});
let previous;
values.forEach((value, i) => {
  const row = $("tbody").insertRow();
  row.insertCell().textContent = "6 月 " + (i+1) + " 日";
  row.insertCell().textContent = value ?? "未采集";
  if (value === null) { previous = null; return; }
  const point = {x:x(i), y:134 - .65 * value};
  if (previous) svg("line", {x1:previous.x, y1:previous.y, x2:point.x, y2:point.y, stroke:"#5944d7","stroke-width":3});
  svg("circle", {cx:point.x, cy:point.y, r:4, fill:"#5944d7"});
  previous = point;
});
function readDay(n) {
  $("#day").value = n;
  const val = values[n-1];
  const text = "6 月 " + n + " 日　" + (val === null ? "未采集" : val + " 人");
  $("#reading").textContent = text;
  $("#day").setAttribute("aria-valuetext", text);
  for (const axis of ["x1","x2"]) guide.setAttribute(axis, x(n-1));
}
let locked = false;
function probe(e) {
  const rect = plot.getBoundingClientRect();
  readDay(Math.max(1, Math.min(7, Math.round(((e.clientX - rect.left) * 350 / rect.width - 10) / 55) + 1)));
}
plot.onpointermove = e => { if (!locked && e.pointerType === "mouse") probe(e); };
plot.onclick = e => {
  const before = $("#day").value;
  probe(e);
  locked = !locked || before !== $("#day").value;
};
$("#day").oninput = e => { locked = true; readDay(+e.target.value); };
readDay(5);

const cmd = $("#cmd"), search = $("#cmd input");
let child = false, query = "", selected = 0, parentIndex = 0;
function renderCommands() {
  const choices = $("#choices");
  choices.replaceChildren();
  $("#cmdTitle").textContent = child ? "切换工作区" : "命令";
  $("#backCmd").textContent = child ? "返回" : "关闭";
  const items = (child ? ["甲组","乙组"] : ["切换工作区","外观设置"]).filter(v => v.includes(search.value));
  if (!items.length) choices.textContent = "没有结果，请修改搜索词";
  selected = Math.min(selected, Math.max(0, items.length-1));
  items.forEach((item, i) => {
    const b = button(item, () => {
      if (item === "切换工作区") {
        query = search.value;
        parentIndex = i;
        child = true;
        search.value = "";
        selected = 0;
        renderCommands();
        search.focus();
      } else {
        cmd.close();
        if (child) $("#command p").textContent = "当前工作区 · " + item;
        else location.hash = "theme";
      }
    });
    b.classList.toggle("chosen", i === selected);
    choices.append(b);
  });
}
function back() {
  if (!child) { cmd.close(); return; }
  child = false;
  search.value = query;
  selected = parentIndex;
  renderCommands();
  search.focus();
}
$("#openCmd").onclick = () => { renderCommands(); cmd.showModal(); search.focus(); };
$("#backCmd").onclick = back;
cmd.oncancel = e => { e.preventDefault(); back(); };
search.oninput = () => { selected = 0; renderCommands(); };
search.onkeydown = e => {
  if (e.isComposing || e.keyCode === 229) return;
  if (e.key === "Escape") { e.preventDefault(); back(); return; }
  if (e.key === "Backspace" && !search.value && child) { e.preventDefault(); back(); }
  if (e.key === "Enter") { e.preventDefault(); $("#choices .chosen")?.click(); }
  if (["ArrowDown","ArrowUp"].includes(e.key)) {
    e.preventDefault();
    selected = Math.max(0, selected + (e.key === "ArrowDown" ? 1 : -1));
    renderCommands();
  }
};

const scheme = matchMedia("(prefers-color-scheme: dark)");
let pref = "system", persisted = true;
try { pref = localStorage.getItem("uidf-demo-theme") || pref; } catch { persisted = false; }
function paintTheme() {
  const dark = pref === "system" ? scheme.matches : pref === "dark";
  $("#theme").classList.toggle("dark", dark);
  $("#theme p").textContent = "当前为" + (dark ? "深色" : "浅色") + (persisted ? "" : " · 仅本次有效");
}
all("[name=theme]").forEach(el => {
  el.checked = el.value === pref;
  el.onchange = () => {
    pref = el.value;
    try { localStorage.setItem("uidf-demo-theme", pref); } catch { persisted = false; }
    paintTheme();
  };
});
scheme.addEventListener("change", paintTheme);
paintTheme();

const modes = all("#auth .segments button");
modes.forEach((mode, i) => {
  mode.onclick = () => {
    modes.forEach(b => b.setAttribute("aria-pressed", b === mode));
    $("#auth form label").hidden = $("#auth form input").disabled = !i;
    if (!i) $("#auth form input").value = "";
    $("#auth form button").textContent = mode.textContent;
    $("#auth p").textContent = "";
  };
});
$("#auth form").onsubmit = e => {
  e.preventDefault();
  $("#auth p").textContent = $("#auth form input").disabled ? "模拟登录 · 邮箱" : "模拟注册 · 昵称、邮箱";
};

const menus = all(".menus>div");
let timer, activeMenu, pinned;
function expand(group) {
  clearTimeout(timer);
  activeMenu = group;
  menus.forEach(m => {
    m.firstElementChild.setAttribute("aria-expanded", m === group);
    m.lastElementChild.hidden = m !== group;
  });
}
menus.forEach(m => {
  const b = m.firstElementChild;
  b.onclick = () => {
    pinned = pinned === m ? null : m;
    expand(pinned);
  };
  m.onpointerenter = e => {
    if (e.pointerType !== "mouse" || pinned || $(".menus").contains(document.activeElement)) return;
    clearTimeout(timer);
    timer = setTimeout(() => expand(m), activeMenu ? 0 : 180);
  };
  m.onpointerleave = () => {
    clearTimeout(timer);
    if (!pinned && !m.contains(document.activeElement)) timer = setTimeout(() => expand(null), 160);
  };
  m.onkeydown = e => {
    if (e.key === "Escape") { pinned = null; expand(null); b.focus(); }
  };
});
function closeOutside(e) {
  if (!activeMenu?.contains(e.target)) { pinned = null; expand(null); }
}
document.addEventListener("focusin", closeOutside);
document.addEventListener("pointerdown", e => {
  if (!$(".menus").contains(e.target)) closeOutside(e);
});
window.addEventListener("hashchange", () => { pinned = null; expand(null); });

const tools = {
  "选择":"M5 3L20 13L13 14L9 21Z", "矩形":"M3 5H21V19H3Z",
  "画笔":"M3 21L5 15L17 3L21 7L9 19Z", "文字":"M4 7V4H20V7M12 4V20M8 20H16"
};
for (const [name,d] of Object.entries(tools)) {
  const b = button(name, () => {
    all(".tools button").forEach(el => el.setAttribute("aria-pressed", el === b));
    $("#dock p").textContent = "当前工具 · " + name;
  });
  const icon = svg("svg",{width:24,height:24,viewBox:"0 0 24 24","aria-hidden":true},b);
  svg("path",{d,stroke:"currentColor",fill:"none","stroke-width":2,"stroke-linejoin":"round"},icon);
  b.prepend(icon);
  $(".tools").append(b);
}
$(".tools button").click();
const gallery = $("#gallery dialog");
for (const [name,sky,hill] of [["薄暮","#796aca","#827099"],["青屿","#3ba1a4","#246a79"],["秋岭","#dc704a","#934528"]]) {
  const b = button("", () => {
    $("#artTitle").textContent = name;
    gallery.querySelector(".art").style.cssText = b.firstChild.style.cssText;
    gallery.showModal();
  });
  b.setAttribute("aria-label", "预览" + name);
  const art = document.createElement("div");
  art.className = "art";
  art.style.setProperty("--sky", sky);
  art.style.setProperty("--hill", hill);
  b.append(art);
  $(".thumbs").append(b);
}
gallery.querySelector("button").onclick = () => gallery.close();

const [number, range] = all("#range input");
range.oninput = () => { number.value = range.value; };
number.oninput = () => { if (number.validity.valid) range.value = number.value; };
$("#range form").onsubmit = e => {
  e.preventDefault();
  $("#range p").textContent = "已保存 " + number.value + " 天";
};

const cast = $("#cast");
let pointer = null, casts = 0;
function inside(e) {
  const rect = cast.getBoundingClientRect();
  return Math.hypot(e.clientX - rect.x - rect.width/2, e.clientY - rect.y - rect.height/2) <= rect.width/2;
}
function cancelAim() {
  pointer = null;
  cast.className = "";
  if (!cast.disabled) $("#skill p").textContent = "已施放 " + casts + " 次";
}
function fire() {
  if (cast.disabled || pointer !== null) return;
  casts++;
  cast.disabled = true;
  cast.textContent = "冷却";
  $("#skill p").textContent = "已施放 " + casts + " 次 · 冷却 1 秒";
  setTimeout(() => {
    cast.disabled = false;
    cast.textContent = "脉冲";
    cancelAim();
  }, 1000);
}
cast.onpointerdown = e => {
  if (pointer !== null || cast.disabled || e.button !== 0 || !inside(e)) return;
  pointer = e.pointerId;
  cast.setPointerCapture(pointer);
  cast.className = "aim";
  $("#skill p").textContent = "松开施放";
};
cast.onpointermove = e => {
  if (pointer !== e.pointerId) return;
  const valid = inside(e);
  cast.className = valid ? "aim" : "cancel";
  $("#skill p").textContent = valid ? "松开施放" : "松开取消";
};
cast.onpointerup = e => {
  if (pointer !== e.pointerId) return;
  cancelAim();
  if (inside(e)) fire();
};
cast.onpointercancel = cast.onlostpointercapture = e => {
  if (e.pointerId === pointer) cancelAim();
};
cast.onclick = e => { if (e.detail === 0) fire(); };
window.addEventListener("blur", cancelAim);
window.addEventListener("hashchange", cancelAim);
const book = $("#booking button");
let reservation;
book.onclick = () => {
  if (reservation) {
    $("#booking p").textContent = reservation + " · 已确认";
    book.textContent = "预约成功";
    book.disabled = true;
    return;
  }
  reservation = "A001 · " + $("#booking select").value;
  $("#booking select").disabled = book.disabled = true;
  book.textContent = "正在预约";
  $("#booking p").textContent = reservation;
  setTimeout(() => {
    book.textContent = "查询原预约";
    book.disabled = false;
    $("#booking p").textContent = reservation + " · 响应超时";
  }, 700);
};
