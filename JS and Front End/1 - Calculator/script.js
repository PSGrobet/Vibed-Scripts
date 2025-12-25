const display = document.getElementById("display");
let currentInput = "";
let lastResult = "";

document.querySelectorAll(".btn").forEach((button) => {
	button.addEventListener("click", () => {
		const value = button.dataset.value;
		const action = button.dataset.action;
		console.log(value);
		console.log(action);

		if (value) {
			handleValue(value);
		} else if (action) {
			handleAction(action);
		}
	});
});

function handleValue(value) {
	if (display.textContent === "0" || currentInput === lastResult) {
		currentInput = value;
	} else {
		currentInput += value;
	}
	updateDisplay();
}

function handleAction(action) {
	switch (action) {
		case "clear":
			currentInput = "";
			break;
		case "delete":
			currentInput = currentInput.slice(0, -1);
			break;
		case "calculate":
			try {
				const result = eval(currentInput);
				lastResult = result;
				lastResult = String(result);
				currentInput = String(result);
				//console.log(`${result}: ${typeof result}`);
				//console.log(`${currentInput}: ${typeof currentInput}`);
			} catch {
				currentInput = "Error";
			}
			break;
	}
	updateDisplay();
	//console.log(`${result}: ${typeof result}`);
}

function updateDisplay() {
	display.textContent = currentInput || "0";
};

