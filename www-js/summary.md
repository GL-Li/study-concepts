## tutorial_javascript_web_app_basics.html

### DOM - Document Object Model

Browser opens a html file, converts it into a DOM in memory and renders it on a display. 

At an event, Javascript updates an element of the DOM and the updated DOM is rendered on the display.

### Event: code that reacts

A web app script is event-driven. When an event happens, for example, a click, typing, a time, or data arriving, the script runs. You give the browser a function and say "call this when X happens". The browers owns the timing.

user clicks --> browser emits a click event --> listenser runs --> DOM update

### Event listenser
A listenser is a function you register with a target - an element, document, ... - together with an event type, which tells the browser to run the function when this event happens.

```Javascript
loadBtn.addEventListener("click", loadTask);
```
where
- loadBtn: the target (`const loadBtn = document.querySelector("#load");`)
- "click": event type. Other standard types
    - "input", "submit", "keydown", "load", ...
- loadTask: the listenser (the function to run)
