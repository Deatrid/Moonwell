/*
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
*/
"use strict";

const taskList = document.querySelector("#task-list");
const taskForm = document.querySelector("#task-form");
const taskInput = document.querySelector("#task-input");
const activeCount = document.querySelector("#active-count");
const announcement = document.querySelector("#announcement");

function updateActiveCount() {
  const tasks = [...taskList.querySelectorAll("input[type=checkbox]")];
  const active = tasks.filter((task) => !task.checked).length;
  activeCount.textContent = String(active);
  const countLabel = document.querySelector(".quiet-count");
  countLabel.textContent = tasks.length === 1 ? "1 задача" : `${tasks.length} задачи`;
}

taskList.addEventListener("change", (event) => {
  if (event.target.matches('input[type="checkbox"]')) {
    const task = event.target.closest("li").querySelector(".task-copy strong").textContent;
    announcement.textContent = event.target.checked
      ? `Задача «${task}» отмечена как выполненная.`
      : `Задача «${task}» снова активна.`;
    updateActiveCount();
  }
});

taskForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const title = taskInput.value.trim();
  if (!title) {
    taskInput.focus();
    return;
  }

  const item = document.createElement("li");
  const label = document.createElement("label");
  const checkbox = document.createElement("input");
  checkbox.type = "checkbox";
  const visualCheck = document.createElement("span");
  visualCheck.className = "task-check";
  visualCheck.setAttribute("aria-hidden", "true");
  const copy = document.createElement("span");
  copy.className = "task-copy";
  const strong = document.createElement("strong");
  strong.textContent = title;
  const small = document.createElement("small");
  small.textContent = "Добавлено сейчас";
  copy.append(strong, small);
  label.append(checkbox, visualCheck, copy);
  const priority = document.createElement("span");
  priority.className = "priority muted";
  priority.textContent = "Новая";
  item.append(label, priority);
  taskList.append(item);

  taskInput.value = "";
  updateActiveCount();
  announcement.textContent = `Добавлена задача «${title}».`;
  taskInput.focus();
});

updateActiveCount();
