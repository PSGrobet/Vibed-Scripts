let secretNumber = Math.floor(Math.random() * 100) + 1; // investigate, whats the range in math,random?, why +1?
let attempts = 10;

const guessInput = document.getElementById('guessInput');
const guessBtn = document.getElementById('guessBtn');
const message = document.getElementById('message');
const attemptsLeft = document.getElementById('attemptsLeft');
const resetBtn = document.getElementById('resetBtn');
const guessList = document.getElementById('guess-list');
// note: notice all the consts, do not confuse with the values that change; these are just 'pointers'(??) to the html element that shows them.
// attemptsLeft.style.color = "green";

guessBtn.addEventListener('click', () => {
  const guess = Number(guessInput.value); // note: type coercion.

  if (!guess || guess < 1 || guess > 100) {
    message.textContent = 'Please enter a number between 1 and 100.';
    return;
  }

  attempts--;
  attemptsLeft.textContent = attempts;
  guessList.style.display = 'block';
  guessList.textContent += numListAdd(attempts, guess);

  if (guess === secretNumber) { // '===' strict equality operator, makes sure type is also the same.
    message.textContent = `Correct! The number was ${secretNumber}.`; // note: the backticks for string interpolation.
	message.classList.add("victory");
    endGame();
  } else if (guess < secretNumber) {
    message.textContent = 'Too low! Try again.';
  } else {
    message.textContent =  'Too high! Try again.';
  }

  if (attempts === 0 && guess !== secretNumber) {
    message.textContent = `Game over! The number was ${secretNumber}`;
	message.classList.add("loss");
    endGame();
  }
  
  switch (attempts) {
    case 10:
      attemptsLeft.style.color = "green";
      break;
    case 9:
      attemptsLeft.style.color = "green";
      break;
    case 8:
      attemptsLeft.style.color = "green";
      break;  
    case 7:
      attemptsLeft.style.color = "yellow";
      break;
    case 6:
      attemptsLeft.style.color = "yellow";
      break;
    case 5:
      attemptsLeft.style.color = "yellow";
      break;
    case 4:
      attemptsLeft.style.color = "yellow";
      break;
    case 3:
      attemptsLeft.style.color = "orange";
      break;
    case 2:
      attemptsLeft.style.color = "orange";
      break;
    case 1:
      attemptsLeft.style.color = "orange";
      break;
    case 0:
      attemptsLeft.style.color = "red";
      break;
  }

  guessInput.value = '';
});

resetBtn.addEventListener('click', () => {
  secretNumber = Math.floor(Math.random() * 100) + 1;
  attempts = 10;
  message.textContent = '';
  attemptsLeft.textContent = attempts;
  guessInput.value = '';
  resetBtn.style.display = 'none';
  guessBtn.disabled = false;
  guessInput.disabled = false;
  attemptsLeft.style.color = "green";
  message.classList.remove("victory");
  message.classList.remove("loss");
  guessList.textContent = "Numbers guessed: ";
  guessList.style.display = "none";
});

function endGame() {
  guessBtn.disabled = true;
  guessInput.disabled = true;
  resetBtn.style.display = 'inline-block';
}

function numListAdd(attemptsNum, newGuess) {
	let string = "";
	if (attemptsNum == 9) {
		string += `${newGuess}`;
	} else if (attempts == 0) {
		string += `, ${newGuess}.`;
	} else {
		string += `, ${newGuess}`;
	} 
	return string;
}

		
