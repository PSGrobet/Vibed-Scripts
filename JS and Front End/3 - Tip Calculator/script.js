// State variables - hold the current values
let billAmount = 0;
let tipPercentage = 20;
let numPeople = 1;

// DOM element references - cached for perfomance
const billInput = document.getElementById('billAmount');
const tipInput = document.getElementById('tipPercentage');
const peopleInput =  document.getElementById('numPeople');
const tipButtons = document.querySelectorAll('.tip-btn');
const resetBtn = document.getElementById('resetBtn');

// Result display elements
const tipAmountDisplay = document.getElementById('tipAmount');
const totalAmountDisplay = document.getElementById('totalAmount');
const perPersonDisplay =  document.getElementById('perPerson');

// Initialize event listeners when page loads
function init() {
    billInput.addEventListener('input', handleBillInput);
    tipInput.addEventListener('input', handleCustomTipInput);
    peopleInput.addEventListener('input', handlePeopleInput);
    resetBtn.addEventListener('click', handleReset);

    tipButtons.forEach(btn => {
        btn.addEventListener('click', handleTipButtonClick);
    });
}

// Handle bill amount input
function handleBillInput(e) { // is it e for 'event'?
    const value = e.target.value; // what does 'target.value' point to?
    // "target is a reference to the object onto which the event was dispatched" (from MDN docs) So yes, basically 'e'  is the event, i.e. a click; 'target' is the 'billInput' object, which points to the text input field with the id 'billAmount' in the html; and 'value' is the value that the element passes.
    // Parse as float, handling invalid input gracefully
    billAmount = parseFloat(value) || 0; // if it can't return a valid float number, then zero.
    calculate();
}

// Handle preset tip button clicks
function handleTipButtonClick(e) {
    const btn = e.target;
    const tip = parseFloat(btn.dataset.tip); // 'dataset' parses attributes in the html element that begin with 'data-'.

    // Update active button state
    // - first, remove 'active' class from any of these buttons that may have it; then add the class to button that was clicked
    tipButtons.forEach(b => b.classList.remove('active'));
    btn.classList.add('active');

    //  Clear custom input and update tip percentage
    tipInput.value = ''; // input element with id 'tipPercentage'
    tipPercentage = tip; 
    // 'tipPercentage' is 20 by default, gets reassigned to the value in the button's data-tip attribute.
    
    // assigning 'active' class to the btn is only for styling purposes; the important part is where you modify the value in the variable 'tipPercentage', used by the function 'calculate()'. 2 separate actions. 
    calculate();
}

function handleCustomTipInput(e) {
    const value = e.target.value;
    tipPercentage = parseFloat(value) || 0;

    // Remove active state from preset buttons
    tipButtons.forEach( b => b.classList.remove('active'));
    calculate();
}

function handlePeopleInput(e) {
    const value = e.target.value; // translates to 'peopleInput.value' an object property.
    // parseInt for whole numbers, minimum of 1
    numPeople = parseInt(value) || 1; // Parse as integer because obvs you won't have fractions of persons
    if (numPeople < 1) numPeople = 1;
    calculate();
}

function calculate() {
    // Calculate tip amount: bill * (percentage / 100)
    const tipAmount = billAmount * (tipPercentage / 100);

    // Calculate total: bill + tip
    const totalAmount = billAmount + tipAmount;

    // Calculate per person total: total / number of people
    const perPerson = totalAmount / numPeople;

    // Update display with formatted values
    updateDisplay(tipAmount, totalAmount, perPerson);

    // just calculate a bunch of constants (remember, these are 'constants' that exist only inside the scope of the function and only when the function is called) and then send the off to another function to update the values on display.
}

// Update all display elements with formatted currency
function updateDisplay(tip, total, perPerson) {
    tipAmountDisplay.textContent = formatCurrency(tip);
    totalAmountDisplay.textContent = formatCurrency(total);
    perPersonDisplay.textContent = formatCurrency(perPerson);

    // grab the constants that 'calculate()' passes as raw numbers, format themm as strings with '$' via 'formatCurrency()' and insert the results into the text content of corresponding html tags
}

// Format number as currency string
function formatCurrency(amount) {
    // Handle invalid numbers
    if (isNaN(amount)) return '$0.00';

    // format to two decimal places with dollar sign
    return '$' + amount.toFixed(2); // toFixed() -> built-in function
}

// Reset all inputs and state to defaults
function handleReset() {
    billAmount = 0;
    tipPercentage = 20;
    numPeople = 1;

    billInput.value = '';
    tipInput.value = '';
    peopleInput.value = '1';

    // Reset active button to 20
    tipButtons.forEach(btn => {
        if (btn.dataset.tip === '20') {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });

    calculate();
}

// Start the application
init();


/**
 * parseInt() and parseFloat() important to process every time you get numbers as input. Can also use '+' like '+string-input' and it's pretty much the same but less explicit.
 * 'toFixed()'  returns a string with the specified number of decimals.
 * 'peopleInput.value' is a 'property' of the object. do `console.dir(peopleInput)` and get all the properties of the object... there are a lot.
 */