---
layout: page
title: Code
permalink: /code/
---

<style>
  pre, code, .highlight, .highlighter-rouge {
    -webkit-user-select: none !important;
    -moz-user-select: none !important;
    -ms-user-select: none !important;
    user-select: none !important;
    -webkit-touch-callout: none !important;
  }

  .protected-code details {
    background-color: #1e1e1e;
    border: 1px solid #333;
    border-radius: 6px;
    margin-bottom: 0.75rem;
    padding: 0.5rem 0.85rem;
  }

  .protected-code summary {
    cursor: pointer;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.92rem;
    font-weight: 600;
    color: #00e676;
    padding: 0.2rem 0;
  }

  .protected-code details[open] > summary {
    margin-bottom: 0.65rem;
  }
</style>

<div class="code-page-notice">
  <p>
    <strong>View-Only Showcase:</strong> Source snippets on this page are protected against direct copying.
    Need the full source files? <a href="{{ '/request-code/' | relative_url }}">Request access here</a>.
  </p>
</div>

<div class="protected-code" id="protected-code" markdown="1">

### ESP32 Traffic Light &amp; Pedestrian Crossing (MicroPython)

A sample snippet from my microcontroller experiments. Right-click, text selection, and copy/cut actions on code blocks are disabled and will redirect you to the source request page.

```python
from machine import Pin
import time

red = Pin(14, Pin.OUT)
yellow = Pin(27, Pin.OUT)
green = Pin(26, Pin.OUT)
ped_button = Pin(12, Pin.IN, Pin.PULL_UP)

def set_lights(r, y, g):
    red.value(r)
    yellow.value(y)
    green.value(g)

while True:
    set_lights(0, 0, 1)
    if ped_button.value() == 0:
        time.sleep(1)
        set_lights(0, 1, 0)
        time.sleep(2)
        set_lights(1, 0, 0)
        time.sleep(5)
```

---

### My Project — Markdown to HTML Static Site Generator

A shell-based static site generator (`build.sh`) using Pandoc to convert nested Markdown directories into HTML while preserving directory structure and assets.

#### Folder Structure

```text
my-project/
├── build.sh
└── site/
    ├── Image.png
    ├── README.md
    ├── _layout/
    │   ├── footer.md
    │   └── header.md
    ├── docs/
    │   └── deep/
    │       └── test.md
    ├── html/
    │   ├── Image.png
    │   ├── README.html
    │   ├── docs/
    │   │   └── deep/
    │   │       └── test.html
    │   ├── index.html
    │   ├── note.html
    │   ├── photo.jpg
    │   ├── posts/
    │   │   └── first-post.html
    │   └── praveen.html
    ├── index.md
    ├── note.md
    ├── posts/
    │   └── first-post.md
    └── praveen.md
```

#### Source Files

<details markdown="1">
<summary>build.sh</summary>

```bash
{% include_relative _code_vault/my-project/build.sh %}
```

</details>

<details markdown="1">
<summary>site/README.md</summary>

````markdown
{% include_relative _code_vault/my-project/site/README.md %}
````

</details>

<details markdown="1">
<summary>site/_layout/footer.md</summary>

```markdown
{% include_relative _code_vault/my-project/site/_layout/footer.md %}
```

</details>

<details markdown="1">
<summary>site/_layout/header.md</summary>

```markdown
{% include_relative _code_vault/my-project/site/_layout/header.md %}
```

</details>

<details markdown="1">
<summary>site/docs/deep/test.md</summary>

```markdown
{% include_relative _code_vault/my-project/site/docs/deep/test.md %}
```

</details>

<details markdown="1">
<summary>site/html/README.html</summary>

```html
{% include_relative _code_vault/my-project/site/html/README.html %}
```

</details>

<details markdown="1">
<summary>site/html/docs/deep/test.html</summary>

```html
{% include_relative _code_vault/my-project/site/html/docs/deep/test.html %}
```

</details>

<details markdown="1">
<summary>site/html/index.html</summary>

```html
{% include_relative _code_vault/my-project/site/html/index.html %}
```

</details>

<details markdown="1">
<summary>site/html/note.html</summary>

```html
{% include_relative _code_vault/my-project/site/html/note.html %}
```

</details>

<details markdown="1">
<summary>site/html/posts/first-post.html</summary>

```html
{% include_relative _code_vault/my-project/site/html/posts/first-post.html %}
```

</details>

<details markdown="1">
<summary>site/html/praveen.html</summary>

```html
{% include_relative _code_vault/my-project/site/html/praveen.html %}
```

</details>

<details markdown="1">
<summary>site/index.md</summary>

```markdown
{% include_relative _code_vault/my-project/site/index.md %}
```

</details>

<details markdown="1">
<summary>site/note.md</summary>

```markdown
{% include_relative _code_vault/my-project/site/note.md %}
```

</details>

<details markdown="1">
<summary>site/posts/first-post.md</summary>

```markdown
{% include_relative _code_vault/my-project/site/posts/first-post.md %}
```

</details>

<details markdown="1">
<summary>site/praveen.md</summary>

```markdown
{% include_relative _code_vault/my-project/site/praveen.md %}
```

</details>

</div>

<script>
(function () {
  var requestCodeUrl = "{{ '/request-code/' | relative_url }}";
  var codeSelector = "pre, code, .highlight, .highlighter-rouge";

  function isTargetInCode(node) {
    if (!node) return false;
    var el = node.nodeType === 1 ? node : node.parentElement;
    return el ? Boolean(el.closest(codeSelector)) : false;
  }

  function isSelectionInCode() {
    var sel = window.getSelection ? window.getSelection() : null;
    if (!sel || sel.rangeCount === 0) return false;
    return isTargetInCode(sel.anchorNode) || isTargetInCode(sel.focusNode);
  }

  function redirectToRequest(event) {
    event.preventDefault();
    event.stopPropagation();
    window.location.href = requestCodeUrl;
  }

  document.addEventListener("selectstart", function (event) {
    if (isTargetInCode(event.target)) {
      event.preventDefault();
    }
  });

  document.addEventListener("dragstart", function (event) {
    if (isTargetInCode(event.target)) {
      event.preventDefault();
    }
  });

  document.addEventListener("contextmenu", function (event) {
    if (isTargetInCode(event.target)) {
      redirectToRequest(event);
    }
  });

  document.addEventListener("copy", function (event) {
    if (isTargetInCode(event.target) || isSelectionInCode()) {
      redirectToRequest(event);
    }
  });

  document.addEventListener("cut", function (event) {
    if (isTargetInCode(event.target) || isSelectionInCode()) {
      redirectToRequest(event);
    }
  });

  document.addEventListener("keydown", function (event) {
    if ((event.ctrlKey || event.metaKey) && (event.key === "c" || event.key === "C" || event.key === "x" || event.key === "X")) {
      if (isTargetInCode(event.target) || isSelectionInCode()) {
        redirectToRequest(event);
      }
    }
  });
})();
</script>
