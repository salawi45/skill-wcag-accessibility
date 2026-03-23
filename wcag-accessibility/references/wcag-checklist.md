# WCAG 2.2 Level AA Checklist

Organized by Principle → Guideline → Success Criterion.
Level A = must, Level AA = must (target), Level AAA = nice-to-have.

---

## Principle 1: Perceivable

### 1.1 Text Alternatives
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 1.1.1 Non-text Content | A | All non-text content has a text alternative. Decorative: `alt=""`. Complex: long description. CAPTCHA: alternative form. |

### 1.2 Time-based Media
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 1.2.1 Audio-only / Video-only (Prerecorded) | A | Provide transcript (audio-only) or audio track/transcript (video-only) |
| 1.2.2 Captions (Prerecorded) | A | Captions for all prerecorded audio in video |
| 1.2.3 Audio Description / Media Alternative | A | Audio description or full text alternative for prerecorded video |
| 1.2.4 Captions (Live) | AA | Captions for live audio in synchronized media |
| 1.2.5 Audio Description (Prerecorded) | AA | Audio description for all prerecorded video |

### 1.3 Adaptable
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 1.3.1 Info and Relationships | A | Structure conveyed by presentation is also in markup (headings, lists, tables, labels) |
| 1.3.2 Meaningful Sequence | A | Reading/navigation order preserved when linearized |
| 1.3.3 Sensory Characteristics | A | Instructions don't rely solely on shape, color, size, position, sound |
| 1.3.4 Orientation | AA | Content not restricted to portrait/landscape only |
| 1.3.5 Identify Input Purpose | AA | Input fields for personal data use autocomplete tokens (e.g., `autocomplete="email"`) |

### 1.4 Distinguishable
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 1.4.1 Use of Color | A | Color not the only visual means of conveying info |
| 1.4.2 Audio Control | A | Auto-playing audio > 3s has pause/stop/volume control |
| 1.4.3 Contrast (Minimum) | AA | 4.5:1 for normal text; 3:1 for large text (18pt / 14pt bold) |
| 1.4.4 Resize Text | AA | Text resizable up to 200% without loss of content/functionality |
| 1.4.5 Images of Text | AA | Use actual text, not images of text (except logotypes) |
| 1.4.10 Reflow | AA | No horizontal scroll at 320px CSS width (single-column reflow) |
| 1.4.11 Non-text Contrast | AA | 3:1 contrast for UI components and graphical objects |
| 1.4.12 Text Spacing | AA | No loss of content when: line-height 1.5×, letter-spacing 0.12em, word-spacing 0.16em, paragraph spacing 2em |
| 1.4.13 Content on Hover or Focus | AA | Hover/focus-triggered content: dismissable, hoverable, persistent |

---

## Principle 2: Operable

### 2.1 Keyboard Accessible
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 2.1.1 Keyboard | A | All functionality operable via keyboard; no timing required |
| 2.1.2 No Keyboard Trap | A | Focus can always move away from any component |
| 2.1.4 Character Key Shortcuts | A | Single-char shortcuts can be turned off, remapped, or active only on focus |

### 2.2 Enough Time
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 2.2.1 Timing Adjustable | A | Time limits can be turned off, adjusted, or extended |
| 2.2.2 Pause, Stop, Hide | A | Moving/blinking/scrolling content > 5s has pause/stop/hide control |

### 2.3 Seizures and Physical Reactions
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 2.3.1 Three Flashes or Below | A | No content flashes > 3 times per second |

### 2.4 Navigable
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 2.4.1 Bypass Blocks | A | Mechanism to skip repeated navigation (skip links) |
| 2.4.2 Page Titled | A | Pages have descriptive `<title>` elements |
| 2.4.3 Focus Order | A | Focus order preserves meaning and operability |
| 2.4.4 Link Purpose (In Context) | A | Link purpose determinable from link text + context |
| 2.4.5 Multiple Ways | AA | Multiple ways to find a page (search, sitemap, etc.) |
| 2.4.6 Headings and Labels | AA | Headings and labels describe topic/purpose |
| 2.4.7 Focus Visible | AA | Keyboard focus indicator visible |
| 2.4.11 Focus Not Obscured (Minimum) | AA | Focused component not entirely hidden by sticky headers/overlays |
| 2.4.12 Focus Not Obscured (Enhanced) | AAA | Focused component fully visible |
| 2.4.13 Focus Appearance | AAA | Focus indicator: min 2px outline, 3:1 contrast |

### 2.5 Input Modalities
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 2.5.1 Pointer Gestures | A | Multipoint/path gestures have single-pointer alternative |
| 2.5.2 Pointer Cancellation | A | Down-event not used to execute function (use up-event or allow abort) |
| 2.5.3 Label in Name | A | Accessible name contains visible label text |
| 2.5.4 Motion Actuation | A | Functionality activated by motion has UI alternative; can be disabled |
| 2.5.7 Dragging Movements | AA | Dragging functionality has single-pointer alternative |
| 2.5.8 Target Size (Minimum) | AA | Interactive target ≥ 24×24 CSS px (with spacing offset exceptions) |

---

## Principle 3: Understandable

### 3.1 Readable
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 3.1.1 Language of Page | A | `lang` attribute on `<html>` |
| 3.1.2 Language of Parts | AA | `lang` on elements where language differs from page |

### 3.2 Predictable
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 3.2.1 On Focus | A | No context change on focus alone |
| 3.2.2 On Input | A | No context change on input unless user is warned |
| 3.2.3 Consistent Navigation | AA | Navigation repeated across pages in same order |
| 3.2.4 Consistent Identification | AA | Components with same function identified consistently |
| 3.2.6 Consistent Help | A | Help mechanisms in same location across pages |

### 3.3 Input Assistance
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 3.3.1 Error Identification | A | Errors identified in text and described to the user |
| 3.3.2 Labels or Instructions | A | Labels or instructions provided for user input |
| 3.3.3 Error Suggestion | AA | Error messages suggest corrections where possible |
| 3.3.4 Error Prevention (Legal/Financial/Data) | AA | Reversible, checked, or confirmable submissions |
| 3.3.7 Redundant Entry | A | Previously entered info auto-populated or available to select |
| 3.3.8 Accessible Authentication (Minimum) | AA | No cognitive function test required for auth (provide alternative) |

---

## Principle 4: Robust

### 4.1 Compatible
| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 4.1.2 Name, Role, Value | A | All UI components: name/role programmatically determinable; states/properties settable |
| 4.1.3 Status Messages | AA | Status messages (success, error, loading) programmatically determined via role or properties without focus |

---

## Common `autocomplete` Token Values (1.3.5)

```
name, honorific-prefix, given-name, family-name
email, tel, url
street-address, address-line1, address-line2
address-level1 (state), address-level2 (city)
postal-code, country-name
cc-name, cc-number, cc-exp, cc-csc
bday, sex, language
username, new-password, current-password
```
