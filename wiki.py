#!/usr/bin/env python3

import logging
import os
import re
import subprocess

def cat(md, name):
  basename = name[name.find('-')+1:]
  basename = basename.split()[-1]
  path = basename + '.md'
  if not os.path.isfile(path):
    return
  # md.write(name.count('.')*'#'+'## '+basename+'\n')
  md.write('\n# '+name+'\n')
  md.write(f'<a id={basename}></a>\n')
  with open(path, 'r') as f:
    for line in f:
      line = re.sub(r'\[\[(\w+)\]\]', r'[\1](#\1)', line)
      md.write(line)
    md.write('\n\n')

def toc(md, path):
  name = path.replace(".md", "")
  md.write(f'\n## {name}\n')
  md.write(f'<a id={name}></a>\n')
  sections = []
  with open(path, 'r') as f:
    section = ''
    secnum = 0
    subsection = ''
    subsecnum = 0
    for line in f:
      for name in re.findall(r'\[\[(\w+)\]\]', line):
        if line[:2] == '* ':
          section = name
          secnum += 1
          subsection = ''
          subsecnum = 0
        elif line[:4] == '  * ':
          subsection = name
          subsecnum += 1
      num = str(secnum) + '.'
      title = section
      if len(subsection) > 0:
        title += '-' + subsection
        num += str(subsecnum)
      sections.append(num+' '+title)
      line = re.sub(r'\[\[(\w+)\]\]', r'[\1](#\1)', line)
      # line = line.replace('*', '1.')
      md.write(line)
  for name in sections:
    cat(md, name)

if __name__ == '__main__':
  with open('wiki.md', 'w') as md:
    header = r'''---
stylesheet: https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/2.10.0/github-markdown.min.css
body_class: markdown-body
pdf_options:
  format: A4
  margin: 30mm 20mm
  displayHeaderFooter: true
  headerTemplate: |-
    <style>
      section {
        margin: 0 auto;
        font-family: system-ui;
        font-size: 11px;
      }
    </style>
    <section>
    </section>
  footerTemplate: |-
    <section>
      <div>
        <span class="pageNumber"></span>
        <!-- /<span class="totalPages"></span> -->
      </div>
    </section>
---

<script async src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/2.7.0/MathJax.js?config=TeX-AMS_CHTML"></script>
<script type="text/x-mathjax-config">
 MathJax.Hub.Config({
 tex2jax: {
 inlineMath: [["$","$"] ],
 displayMath: [ ['$$','$$'], ["\\[","\\]"] ]
 }
 });
</script>
'''
    command = ['git', 'log', "--pretty=format:'%ad %h'", '--date=short', '--no-color', '--no-decorate']
    commit = subprocess.run(command, capture_output=True, text=True).stdout.replace("'", '').splitlines()[0]
    md.write(header)
    md.write('# k18-analyzer wiki \n\n')
    print(commit)
    md.write(f'<div style="text-align: right;">{commit}</div>\n')
    toc(md, 'Home.md')
# cat README.md >> wiki.md
# md2pdf wiki.md
