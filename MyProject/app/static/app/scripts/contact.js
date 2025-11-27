let button = $('input[type="submit"], button[type="submit"]');
button.mouseover(function (e) { button.css('color', 'purple') });  //коралловый при наведении
button.mouseout(function (e) { button.css('color', 'black') });    //черный

// ¬се пол€ ввода - мен€ем фон
let inputs = $('input[type="text"], input[type="email"], input[type="Password"], textarea');
console.log(inputs);

inputs.each(function () {
    let element = $(this);
    element.on('focus', function (e) {
        element.css('background-color', 'lightcoral')    //коралловый при наведении на поле
    });
    element.on('blur', function (e) {
        element.css('background-color', 'white')
    });
});

