# Responsive images, video, and embedded media

## Layout safety

```css
img,
video,
iframe,
svg {
  max-inline-size: 100%;
}
```

Set intrinsic width and height or `aspect-ratio` to reserve space and reduce layout shift.

## Responsive delivery

Use `srcset` and `sizes`, `<picture>` for art direction, or the framework's responsive image component. The `sizes` value must reflect the rendered layout; an incorrect value can cause oversized downloads.

Do not download a desktop hero image and hide most of it on mobile. Provide an appropriate crop or asset.

## Object fitting

`object-fit: cover` can crop critical content. Define the focal point and inspect all target aspect ratios. Use `contain` for diagrams or product screenshots where every edge matters.

## Video

- keep controls reachable and large enough;
- provide captions where required;
- avoid autoplay with sound;
- avoid placing essential text only inside video;
- choose poster images sized for mobile;
- ensure fullscreen and orientation changes recover cleanly.

## Embeds

Third-party iframes often have fixed dimensions. Wrap them in a responsive aspect-ratio container and test their own internal mobile behavior. A responsive outer frame cannot repair a desktop-only embedded application.
