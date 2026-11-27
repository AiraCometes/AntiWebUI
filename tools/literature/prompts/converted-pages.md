# Notes on converted sources

- A page converted from HTML by pandoc holds the page's main element only. Skip site navigation: breadcrumb lists at the top, author photos and social links, "Recommended for you" or "Related posts" lists at the end, and notes that say link text is shown when JavaScript is off.
- The page's title heading may keep text that the site's buttons put there (for example "Stay organized with collections Save and categorize content based on your preferences."). Use the heading exactly as written in the Markdown for locators, buttons and all.
- Headings that are empty (a line of only `###`) are not locators; use the nearest real heading above.
- Lines starting with `#` inside a fenced code block are code comments, not headings.
- A source joined from several files has a heading per file, either the file's own title or a `# File: <path>` heading added by the main session; use it as a locator like any other heading.
- Slides converted by anydoc carry a `## Slide N` heading added by the main session before each slide; the speaker notes are the block quotes (lines starting with `>`) under it, and they are part of the source. Use `§ Slide N` as the locator. Picture file names (lines such as `pixel.png`) are not claims.
- Image alt text and picture captions are claims only when they state something in prose.
