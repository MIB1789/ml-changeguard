const run = document.getElementById("run");
const states = [document.getElementById("s1"), document.getElementById("s2"), document.getElementById("s3")];
const report = document.getElementById("report");
const runState = document.querySelector(".run-state");
const updated = document.querySelector(".updated");

run.addEventListener("click", async () => {
  run.disabled = true;
  run.textContent = "Выполняется проверка…";
  runState.className = "run-state running";
  runState.innerHTML = "<i></i>Идёт проверка";
  updated.textContent = "Три этапа · выполняются последовательно";

  for (const state of states) {
    state.textContent = "Агент анализирует…";
    state.className = "state active";
    await new Promise(resolve => setTimeout(resolve, 650));
    state.textContent = "Готово · результат включён в паспорт";
    state.className = "state done";
  }

  report.classList.remove("hidden");
  run.textContent = "Проверка завершена";
  runState.className = "run-state complete";
  runState.innerHTML = "<i></i>Готово к проверке человеком";
  updated.textContent = "Все три этапа завершены · демо-результат";
  report.scrollIntoView({ behavior: "smooth", block: "start" });
});
