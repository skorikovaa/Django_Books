let button = $('input[type="submit"]');
button.mouseover(function (e) { button.css('color', 'red') });
button.mouseout(function (e) { button.css('color', 'black') });

let inputs = $('input[type="text"], input[type="email"], textarea');
console.log(inputs);

inputs.each(function () {
    let element = $(this);
    element.on('focus', function (e) {
        element.css('background-color', '#e6e6e6')
    });
    element.on('blur', function (e) {
        element.css('background-color', '#FFFFFF')
    });
});