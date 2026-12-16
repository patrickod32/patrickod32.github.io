# Patrick O’Donnell

Open index.html in a browser. To publish, serve this folder as a static site. No server software or database is required.

To add a post, create a Markdown file in reports following the title, author/date and original link format of an existing post. Use a unique filename. Run `python3 build.py` with Pandoc installed and commit the generated HTML alongside your changes. Edit the homepage text in build.py. Styles and animation live in style.css and site.js.

The generator uses Python 3, Pandoc and rsvg-convert (librsvg). Add article descriptions and project summaries in content.py. Run python3 build.py and python3 check.py before committing generated files. The sitemap, RSS, sharing images, llms.txt and Markdown files are generated automatically.

## Traffic measurements

Visit /analytics/ to opt out on a browser. The opt-out is local to that browser profile. The monitoring manifest at /monitor.json lists each canonical URL, a check URL with ?monitor=dot that suppresses analytics, and the SHA-256 of the published HTML bytes. Use the check URLs for browser monitoring. The manifest contains only public content metadata. It does not report visits or authenticate agents. Run node analytics/check.cjs to test the loader.
