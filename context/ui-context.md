# UI Context

## Theme

The application follows a **dark-first AI forensics dashboard** design.

The visual language emphasizes technical precision and explainability rather than marketing aesthetics. The interface should resemble a lightweight forensic analysis workstation, highlighting intermediate computer vision outputs alongside the final prediction.

Characteristics:

- Dark theme only (no light mode)
- High contrast
- Minimal gradients
- Flat layered surfaces
- Color used only to communicate state
- Fast, distraction-free interactions
- Information-dense without feeling cluttered

The UI should reinforce that this is an engineering tool rather than a consumer application.

---

# Colors

All colors must be exposed through CSS custom properties.

No hardcoded colors are allowed.

| Role | CSS Variable | Value |
|------|--------------|--------|
| Page Background | `--bg-base` | `#09090B` |
| Surface | `--bg-surface` | `#18181B` |
| Elevated Surface | `--bg-elevated` | `#27272A` |
| Primary Text | `--text-primary` | `#FAFAFA` |
| Secondary Text | `--text-secondary` | `#D4D4D8` |
| Muted Text | `--text-muted` | `#A1A1AA` |
| Primary Accent | `--accent-primary` | `#3B82F6` |
| Secondary Accent | `--accent-secondary` | `#06B6D4` |
| Success | `--state-success` | `#22C55E` |
| Warning | `--state-warning` | `#EAB308` |
| Error | `--state-error` | `#EF4444` |
| Border | `--border-default` | `#3F3F46` |
| Divider | `--border-muted` | `#27272A` |
| Card Shadow | `--shadow-color` | `rgba(0,0,0,0.35)` |

---

# Typography

| Role | Font | Variable |
|------|------|----------|
| UI Text | Inter | `--font-sans` |
| Code / Numbers | JetBrains Mono | `--font-mono` |

Typography hierarchy

- Heading
  - 28px
  - Semibold

- Section Heading
  - 18px
  - Semibold

- Body
  - 14px

- Caption
  - 12px

Prediction score uses

JetBrains Mono

for better readability.

---

# Border Radius

| Context | Class |
|----------|-------|
| Small Controls | `rounded-md` |
| Buttons | `rounded-lg` |
| Cards | `rounded-xl` |
| Dialogs | `rounded-2xl` |
| Images | `rounded-xl` |

---

# Component Library

Frontend stack

- React
- Next.js
- TypeScript
- Tailwind CSS
- shadcn/ui

Use shadcn/ui components whenever possible.

Required components

- Card
- Button
- Badge
- Progress
- Separator
- Tooltip
- Alert
- Tabs
- Accordion
- Dialog
- Scroll Area

Avoid writing custom components when an equivalent exists.

---
## Optional Live Demo

For the optional camera-based demo, the interface should prioritize a simple, responsive experience:

- Live camera preview
- Current prediction label and probability
- A compact evidence strip for the strongest contributing features
- A lightweight status indicator for camera access and inference latency

This demo should remain a thin presentation layer over the core forensic pipeline and should not replace the main analysis dashboard.
# Layout Patterns

## Overall Layout

```
+-----------------------------------------------------------+
| Navbar                                                    |
+-----------------------------------------------------------+

+-------------------------+---------------------------------+
|                         |                                 |
|     Upload / Camera     |     Prediction Summary          |
|                         |                                 |
+-------------------------+---------------------------------+

+-----------------------------------------------------------+
| Feature Evidence Dashboard                                |
+-----------------------------------------------------------+

+----------------+----------------+--------------------------+
| FFT            | Moiré          | Texture                  |
+----------------+----------------+--------------------------+

+----------------+----------------+--------------------------+
| Blur           | JPEG           | Reflection               |
+----------------+----------------+--------------------------+

+-----------------------------------------------------------+
| Final Confidence Analysis                                 |
+-----------------------------------------------------------+
```

---

## Navbar

Contains

- Logo
- Project title
- GitHub link
- Theme indicator (read-only)

Height

```
64 px
```

---

## Upload Section

Supports

- Drag & Drop
- File Picker
- Camera Capture

Displays

- Uploaded image preview
- Filename
- Resolution

---

## Prediction Card

Displays

```
Prediction

SCREEN

Probability

96.4%

Confidence

High
```

Large centered probability.

Color

Green

↓

Real

Red

↓

Screen

---

## Evidence Dashboard

One card per feature module.

Cards

- Frequency
- Moiré
- Texture
- Edge
- Blur
- JPEG
- Photometric
- Reflection

Each card shows

```
Feature Score

Evidence

Confidence
```

---

## Feature Details

Expandable accordion.

Shows

```
FFT Peak Density

0.91

High
```

etc.

Useful during interviews.

---

## Confidence Section

Displays

```
Rule Engine

0.92

Logistic Regression

0.89

Agreement

97%

Confidence

High
```

Use

Progress bars

instead of raw numbers.

---

## Debug Section

Visible only in

Debug Mode.

Contains

- FFT spectrum
- Moiré visualization
- Edge map
- Blur heatmap
- Reflection mask
- Feature vector

Hidden during normal usage.

---

# Component Guidelines

## Cards

Every module is displayed inside a Card.

Cards contain

- Title
- Score
- Status
- Expandable Details

---

## Progress Bars

Used for

- Probability
- Confidence
- Individual feature scores

Never use pie charts.

---

## Tables

Used for

Feature Registry

Benchmark Results

Latency

---

## Accordions

Used for

Detailed explanations

Avoid overwhelming users.

---

## Alerts

Use

Green

↓

Real Photo

Red

↓

Screen Recapture

Yellow

↓

Low Confidence

---

# Icons

Use

Lucide React

Only outline icons.

Sizes

Inline

```
h-4 w-4
```

Buttons

```
h-5 w-5
```

Large Cards

```
h-8 w-8
```

Suggested icons

Upload

```
Upload
```

Camera

```
Camera
```

Prediction

```
ShieldCheck
```

Warning

```
TriangleAlert
```

FFT

```
Activity
```

Features

```
Layers
```

Reflection

```
Sparkles
```

Settings

```
SlidersHorizontal
```

---

# Motion

Keep animations minimal.

Allowed

- Fade In
- Progress Animation
- Card Hover
- Accordion Expand

Duration

```
150–250 ms
```

No bouncing animations.

---

# Responsiveness

Support

Desktop

↓

Primary

Tablet

↓

Secondary

Mobile

↓

Optional

Feature dashboard should collapse into a single column on screens below 1024px.

---

# Accessibility

- WCAG AA contrast
- Keyboard accessible
- Visible focus rings
- Alt text for images
- Semantic HTML
- Screen reader labels

---

# Dashboard Sections

The final application should expose the following sections:

1. Upload Image
2. Prediction Summary
3. Confidence Score
4. Rule Engine Evidence
5. Logistic Regression Score
6. Feature Module Dashboard
7. Feature Details
8. Debug Visualizations (Developer Mode)
9. Latency & Benchmark
10. Model Information

---

# Design Principles

The UI must communicate **trust** through transparency.

Instead of showing only:

```
Prediction

SCREEN
```

the interface should answer:

- Why?
- Which features contributed?
- How confident is the system?
- How fast was inference?
- What evidence supports the decision?

The dashboard should feel like a lightweight forensic workstation, allowing both engineers and interviewers to inspect the reasoning process behind every prediction.