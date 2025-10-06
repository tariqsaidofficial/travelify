# Fonts Assets

This folder contains custom fonts used in the Travelify app.

## Structure

- `primary/` - Primary app font family
- `secondary/` - Secondary font for headings or special text
- `icons/` - Icon fonts (if using custom icon fonts)

## Naming Convention

- Use font family name: `Roboto-Regular.ttf`
- Include weight in filename: `Roboto-Bold.ttf`, `Roboto-Light.ttf`
- Use consistent naming: `FontFamily-Weight.extension`

## Supported Formats

- TTF (TrueType Font) - recommended
- OTF (OpenType Font) - for advanced typography

## Font Weights

- Thin: 100
- Light: 300
- Regular: 400
- Medium: 500
- SemiBold: 600
- Bold: 700
- ExtraBold: 800
- Black: 900

## Usage in pubspec.yaml

```yaml
flutter:
  fonts:
    - family: Roboto
      fonts:
        - asset: assets/fonts/primary/Roboto-Regular.ttf
          weight: 400
        - asset: assets/fonts/primary/Roboto-Bold.ttf
          weight: 700
```

## Arabic Font Support

- Ensure fonts support Arabic script
- Include RTL-compatible fonts
- Test with Arabic text for proper rendering
