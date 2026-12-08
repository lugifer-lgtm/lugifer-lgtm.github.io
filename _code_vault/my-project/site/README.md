# About Us

We are Priyanshu, Kanishk, and Praveen Palaniappan, part of Group 1.

## Our Project

Our project is a simple markdown to html converter. 

The purpose of our project is to convert Markdown files into HTML files.

## What We Are Learning

Through this project, we are learning:

- ⁠Shell scripting
- ⁠Usage of `pandoc`
- Troubleshooting and debugging Shell scripts.

## How Our Tool Works

Our tool takes a directory that contains Markdown files, processes it and converts it into a directory of HTML files.

First, the user gives the folder name, in our case `site`, to the ⁠ build.sh ⁠ script.

The script then looks for all the Markdown files in that folder.

Each Markdown file is converted into an HTML file using Pandoc.

The HTML files are saved inside a new ⁠ `html` ⁠ directory.

The script also adds the header at the top and the footer at the bottom of each HTML file.

For example, if the directory ⁠ `site` ⁠ contains ⁠ `index.md` ⁠, ⁠ `about.md`, `notes.md` ⁠and `photo.png`, the tool creates ⁠ `index.html`⁠, `about.html`, `notes.html` ⁠and copies `photo.png` inside the ⁠ html ⁠ folder.

## Key Features & Additions

This static site generator incorporates three core additions to expand its build capabilities:
1. **Title Extraction (Addition 3):** Automatically parses the first `# Heading` of each Markdown file using `grep` and `sed`, setting it as the HTML document title via Pandoc metadata.
2. **Subdirectory Support (Addition 4):** Automatically detects nested subfolders (such as `posts/`) and mirrors them in the output directory to organize converted HTML files cleanly.
3. **Recursive Processing (Addition 5):** Uses a recursive `find` loop to traverse any depth of nested folders dynamically, generating matching output directories while bypassing system folders like `_layout/` and `html/`.

## How to Run `build.sh`
Download `isc-project-1.zip` file. It contains `build.sh`,  `site` and `_layout`.

Open terminal and open the directory of `isc-project-1`.

```
home/user/isc-project-1: ls 
> build.sh      site

home/user/isc-project-1: ls site
> _layout   index.md    notes.md    README.md   photo.png
```

Here `_layout` contains `header.md` and `footer.md`.

Let us run the command `./build.sh`:

```
home/user/isc-project-1: ./build.sh site
> Building: index.md --> index.html
> Building: notes.md --> notes.html
> Building: README.md --> README.html
> Copying: site/photo.png --> site/html/photo.png
```

You have succesfully converted files from `.md` to `.html` format.

-----

 Now, let us review our newly made `html` directory.

 ```
 home/user/isc-project-1: ls 
> build.sh      site

home/user/isc-project-1: ls site
> _layout   index.md    notes.md    README.md   html

home/user/isc-project-1: ls site/html
> index.html    notes.html    README.html   photo.png
```

## Credit
Kanishk: Built the `build.sh` Shell script for the project and debugged errors.

Praveen Palaniappan: Built script for the additional features and debugged `build.sh`.

Priyanshu: Built `README.md`, `index.md` and `notes.md` and helped in testing of the script.

#### NOTE: We admit to using AI for troubleshooting our script and took assistance from it at certain dead ends. We assure the final submission was written and tested by our group and is not a product of plagarism.