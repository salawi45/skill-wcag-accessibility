# ARIA Patterns for Common UI Widgets

Based on the WAI-ARIA Authoring Practices Guide (APG).
Use these patterns when building custom interactive components.

> **Rule of ARIA**: Always prefer native HTML elements. Use ARIA only when no semantic HTML exists.

---

## Button

Use `<button>` always. If you must use a `<div>`:
```html
<div role="button" tabindex="0" aria-pressed="false" onclick="..." onkeydown="handleKey">
  Label
</div>
```
- `aria-pressed` for toggle buttons
- `aria-expanded` for disclosure buttons
- `aria-disabled="true"` instead of `disabled` when you need it focusable

---

## Modal Dialog

```html
<!-- Trigger -->
<button aria-haspopup="dialog" aria-controls="dialog1">Open</button>

<!-- Dialog -->
<div role="dialog" id="dialog1" aria-modal="true" aria-labelledby="dialog-title" aria-describedby="dialog-desc">
  <h2 id="dialog-title">Title</h2>
  <p id="dialog-desc">Description</p>
  <!-- content -->
  <button>Close</button>
</div>
```

**Focus management**:
1. On open: move focus to first focusable element or dialog itself
2. Trap focus inside (Tab / Shift+Tab cycle within dialog)
3. On close (Escape or close button): return focus to trigger

```js
// Focus trap example
dialog.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') closeDialog();
  if (e.key === 'Tab') {
    const focusable = dialog.querySelectorAll('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])');
    const first = focusable[0];
    const last = focusable[focusable.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }
});
```

---

## Accordion

```html
<div>
  <h3>
    <button aria-expanded="false" aria-controls="panel1" id="accordion1">
      Section Title
    </button>
  </h3>
  <div id="panel1" role="region" aria-labelledby="accordion1" hidden>
    Content
  </div>
</div>
```

**Keyboard**: Enter/Space toggle. Optional: Up/Down arrows move between headers.

---

## Tabs

```html
<div role="tablist" aria-label="Label for tab group">
  <button role="tab" aria-selected="true" aria-controls="panel1" id="tab1">Tab 1</button>
  <button role="tab" aria-selected="false" aria-controls="panel2" id="tab2" tabindex="-1">Tab 2</button>
</div>

<div role="tabpanel" id="panel1" aria-labelledby="tab1">Content 1</div>
<div role="tabpanel" id="panel2" aria-labelledby="tab2" hidden>Content 2</div>
```

**Keyboard**:
- Left/Right (or Up/Down) arrows move between tabs
- Home/End jump to first/last tab
- Selected tab is `tabindex="0"`, others are `tabindex="-1"`
- Activate tab on focus (automatic activation) or on Enter/Space (manual activation)

---

## Dropdown / Combobox

```html
<label for="combo">Choose option</label>
<input type="text" id="combo" role="combobox"
  aria-autocomplete="list"
  aria-expanded="false"
  aria-controls="listbox1"
  aria-activedescendant="">

<ul id="listbox1" role="listbox" aria-label="Options">
  <li role="option" id="opt1" aria-selected="false">Option 1</li>
  <li role="option" id="opt2" aria-selected="false">Option 2</li>
</ul>
```

**Keyboard**: Down opens list, Up/Down navigate options, Enter selects, Escape closes and returns focus.

---

## Menu / Menubar

```html
<nav aria-label="Main">
  <ul role="menubar">
    <li role="none">
      <a role="menuitem" href="/">Home</a>
    </li>
    <li role="none">
      <button role="menuitem" aria-haspopup="menu" aria-expanded="false">Products</button>
      <ul role="menu" aria-label="Products">
        <li role="none"><a role="menuitem" href="/products/a">Product A</a></li>
      </ul>
    </li>
  </ul>
</nav>
```

**Note**: Use `role="menu"` only for application menus (like desktop app menus). For site navigation, `<nav>` with a list is sufficient — no ARIA roles needed.

---

## Alert / Status Messages

```html
<!-- Assertive: urgent errors, use sparingly -->
<div role="alert" aria-live="assertive" aria-atomic="true">
  Error: Form submission failed.
</div>

<!-- Polite: non-urgent updates -->
<div role="status" aria-live="polite" aria-atomic="true">
  Changes saved.
</div>

<!-- Loading state on a region -->
<div aria-busy="true" aria-label="Loading results...">
  <span aria-hidden="true">⏳</span>
</div>
```

**Key**: The live region must exist in the DOM before content is injected — don't create it dynamically.

---

## Tooltip

```html
<button aria-describedby="tip1">
  Settings
</button>
<div role="tooltip" id="tip1">
  Configure application settings
</div>
```

- Show on hover AND focus
- Don't put essential info only in tooltip
- Hoverable: pointer can move onto tooltip without it dismissing (WCAG 1.4.13)

---

## Progress / Loading

```html
<!-- Determinate -->
<div role="progressbar" aria-valuenow="65" aria-valuemin="0" aria-valuemax="100" aria-label="Upload progress">
  65%
</div>

<!-- Indeterminate -->
<div role="progressbar" aria-label="Loading..." aria-valuetext="Loading, please wait"></div>
```

---

## Data Table

```html
<table>
  <caption>Monthly Sales Data</caption>
  <thead>
    <tr>
      <th scope="col">Month</th>
      <th scope="col">Revenue</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">January</th>
      <td>$10,000</td>
    </tr>
  </tbody>
</table>
```

- Always use `<caption>` or `aria-label`
- Use `scope="col"` / `scope="row"` on `<th>` elements
- Complex tables: use `id` + `headers` attributes

---

## Skip Link

```html
<!-- First element in <body> -->
<a href="#main-content" class="skip-link">Skip to main content</a>

<!-- Target -->
<main id="main-content" tabindex="-1">
  ...
</main>
```

```css
.skip-link {
  position: absolute;
  top: -40px;
  left: 0;
  z-index: 9999;
  padding: 8px;
  background: #000;
  color: #fff;
}
.skip-link:focus {
  top: 0;
}
```

---

## Icon Buttons

```html
<!-- With visible label -->
<button>
  <svg aria-hidden="true" focusable="false">...</svg>
  Delete item
</button>

<!-- Icon only — needs accessible name -->
<button aria-label="Delete item">
  <svg aria-hidden="true" focusable="false">...</svg>
</button>
```

Always `aria-hidden="true"` and `focusable="false"` on decorative SVGs.

---

## Form Error Pattern

```html
<div>
  <label for="email">Email <span aria-hidden="true">*</span></label>
  <span id="email-hint" class="hint">We'll send a confirmation.</span>
  <input type="email" id="email"
    aria-required="true"
    aria-describedby="email-hint email-error"
    aria-invalid="true">
  <span id="email-error" role="alert">
    Please enter a valid email address.
  </span>
</div>
```

---

## Breadcrumb

```html
<nav aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/products">Products</a></li>
    <li><span aria-current="page">Widget X</span></li>
  </ol>
</nav>
```
