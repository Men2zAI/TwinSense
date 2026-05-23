---
name: Precision Agronomy UI
colors:
  surface: '#131314'
  surface-dim: '#131314'
  surface-bright: '#3a393a'
  surface-container-lowest: '#0e0e0f'
  surface-container-low: '#1c1b1c'
  surface-container: '#201f20'
  surface-container-high: '#2a2a2b'
  surface-container-highest: '#353436'
  on-surface: '#e5e2e3'
  on-surface-variant: '#baccb0'
  inverse-surface: '#e5e2e3'
  inverse-on-surface: '#313031'
  outline: '#85967c'
  outline-variant: '#3c4b35'
  surface-tint: '#2ae500'
  primary: '#efffe3'
  on-primary: '#053900'
  primary-container: '#39ff14'
  on-primary-container: '#107100'
  inverse-primary: '#106e00'
  secondary: '#bdf4ff'
  on-secondary: '#00363d'
  secondary-container: '#00e3fd'
  on-secondary-container: '#00616d'
  tertiary: '#fff8f7'
  on-tertiary: '#442927'
  tertiary-container: '#ffd3ce'
  on-tertiary-container: '#7a5955'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#79ff5b'
  primary-fixed-dim: '#2ae500'
  on-primary-fixed: '#022100'
  on-primary-fixed-variant: '#095300'
  secondary-fixed: '#9cf0ff'
  secondary-fixed-dim: '#00daf3'
  on-secondary-fixed: '#001f24'
  on-secondary-fixed-variant: '#004f58'
  tertiary-fixed: '#ffdad6'
  tertiary-fixed-dim: '#e7bdb8'
  on-tertiary-fixed: '#2c1513'
  on-tertiary-fixed-variant: '#5d3f3c'
  background: '#131314'
  on-background: '#e5e2e3'
  surface-variant: '#353436'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.05em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 8px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 32px
  container-max: 1440px
---

## Brand & Style
The design system is engineered for high-stakes, data-intensive environments within the precision farming sector. It balances industrial reliability with cutting-edge technological sophistication. The aesthetic is a fusion of **Modern Minimalism** and **High-Contrast Dark Mode**, optimized for low-light conditions and outdoor display legibility.

The UI should evoke a sense of absolute control, accuracy, and futuristic efficiency. Visual weight is prioritized for real-time telemetry, utilizing high-vibrancy accents against a muted, deep-gray canvas to guide the user's attention to critical alerts and system statuses.

## Colors
The palette is built on a "Midnight-Ink" foundation to reduce eye strain during prolonged monitoring. 

- **Primary (Neon Green):** Reserved for "Active," "Optimal," and "Growth" status indicators. It represents life and successful system operation.
- **Secondary (Electric Blue):** Used for "Data," "Connectivity," and "Hydration" metrics. It provides a cool-toned counterpoint to the primary green.
- **Neutrals:** The background uses a near-black gray to provide maximum contrast for the neon accents. Surface containers use subtle increments of lightness to establish hierarchy.
- **Semantic Colors:** Use a sharp Red (#FF3B30) for critical hardware failures and Amber (#FFD60A) for predictive maintenance warnings.

## Typography
This design system utilizes **Inter** exclusively to ensure maximum legibility across dense data tables and complex dashboards. 

- **Data Emphasis:** Large display sizes are used for primary metrics (e.g., Soil Moisture %). 
- **Labels:** Small labels use a semi-bold weight and increased letter spacing with uppercase transformation to differentiate metadata from interactive content.
- **Hierarchy:** Use variable font weights to distinguish between hardware IDs (Medium/Semi-bold) and descriptive text (Regular).

## Layout & Spacing
The layout follows a strict **12-column fluid grid** for desktop, collapsing to a single column for mobile monitoring. 

- **Rhythm:** A base-8 spacing system ensures mathematical consistency. All padding and margins must be multiples of 8px.
- **Density:** Dashboards should prioritize "at-a-glance" density. Use 16px internal padding for cards to maximize the amount of visible data on a single screen without sacrificing clarity.
- **Alignment:** All data points must align to the baseline grid to maintain the "High-Tech" precision aesthetic.

## Elevation & Depth
In this dark-mode environment, depth is conveyed through **Tonal Layers** and **Low-Contrast Outlines** rather than heavy shadows.

- **Background:** Level 0 (#0A0A0B).
- **Cards/Containers:** Level 1 (#161618) with a 1px solid border (#27272A).
- **Interactive Hover:** Level 2 (#1F1F22).
- **Overlays/Modals:** Level 3 (#27272A) with a subtle "Neon Glow" outer shadow (0px 0px 15px rgba(57, 255, 20, 0.1)) to indicate the component is active and floating.

## Shapes
The shape language is **Soft (0.25rem)**. This slight rounding bridges the gap between industrial rigidity and modern software approachable.

- **Buttons & Inputs:** Use the base 4px (0.25rem) radius.
- **Large Cards:** May scale up to 8px (0.5rem) to provide a softer frame for complex charts.
- **Status Pills:** Utilize a full pill-shape (100px) to distinguish them clearly from interactive buttons.

## Components
- **Buttons:** Primary buttons use a solid Neon Green background with black text for maximum contrast. Secondary buttons use a transparent background with an Electric Blue border.
- **Data Viz:** Charts should use the Electric Blue for primary trend lines and Neon Green for "Target" or "Threshold" lines. Use subtle grid lines in #1F2937.
- **Inputs:** Dark field fills (#0A0A0B) with a 1px border. On focus, the border transitions to Electric Blue with a subtle 2px outer glow.
- **Chips/Status:** Use a "dimmed" background (e.g., 10% opacity Neon Green) with 100% opacity text for status indicators to prevent the UI from becoming visually overwhelming.
- **Gauges:** Circular gauges should be used for critical metrics like tank levels or battery life, utilizing the Secondary Electric Blue as the fill color.
- **Telemetry Cards:** Cards should feature a "Micro-chart" sparkline in the header to show the last 60 minutes of data trends.