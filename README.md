<h1 align="center">Scorpion</h1>

<p align="center">
  <b>PID line follower robot</b> with an Arduino Nano, a QTR-8A sensor bar and a suction fan<br>
  Made by <b>D43m0nd</b>
</p>

<p align="center">
  <a href="#3d-model">3D model</a> ·
  <a href="#what-is-inside">Parts</a> ·
  <a href="#wiring">Wiring</a> ·
  <a href="#pcb">PCB</a> ·
  <a href="#3d-printed-parts">3D printing</a> ·
  <a href="#enclosure">Enclosure</a> ·
  <a href="#upload-the-code">Code</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#tuning">Tuning</a>
</p>

<p align="center">
  <img src="images/robot.png" alt="Scorpion line follower robot" width="100%">
</p>

## 3D model

Drag the model with the mouse to rotate it and use the wheel to zoom.

```stl
solid Scorpion
facet normal 0 0 1
outer loop
vertex -31.7 84.5 1.6
vertex -33.5 87.5 1.6
vertex -37 87.5 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -37 87.5 0
vertex -33.5 87.5 0
vertex -31.7 84.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 84.5 1.6
vertex -37 87.5 1.6
vertex -38.7 84.5 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 84.5 0
vertex -37 87.5 0
vertex -31.7 84.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -31.7 84.5 1.6
vertex -34.1 82.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.1 82.7 0
vertex -31.7 84.5 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 82.7 1.6
vertex -31.7 84.5 1.6
vertex -34.6 83.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 83.7 0
vertex -31.7 84.5 0
vertex -34.1 82.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.6 83.7 1.6
vertex -31.7 84.5 1.6
vertex -38.7 84.5 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 84.5 0
vertex -31.7 84.5 0
vertex -34.6 83.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 83.7 1.6
vertex -38.7 84.5 1.6
vertex -36.3 82.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.3 82.7 0
vertex -38.7 84.5 0
vertex -35.8 83.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.3 82.7 1.6
vertex -38.7 84.5 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -38.7 84.5 0
vertex -36.3 82.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.1 82.7 1.6
vertex -34.1 77.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.1 77.7 0
vertex -34.1 82.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 77.7 1.6
vertex -34.1 82.7 1.6
vertex -34.6 81.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 81.7 0
vertex -34.1 82.7 0
vertex -34.1 77.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 81.7 1.6
vertex -36.3 82.7 1.6
vertex -36.3 77.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.3 77.7 0
vertex -36.3 82.7 0
vertex -35.8 81.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.3 77.7 1.6
vertex -36.3 82.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -36.3 82.7 0
vertex -36.3 77.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 77.7 1.6
vertex -34.6 81.7 1.6
vertex -35.8 81.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 81.7 0
vertex -34.6 81.7 0
vertex -34.1 77.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.6 78.7 1.6
vertex -35.8 81.7 1.6
vertex -35.8 78.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 78.7 0
vertex -35.8 81.7 0
vertex -34.6 78.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.1 77.7 1.6
vertex -34.1 72.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.1 72.7 0
vertex -34.1 77.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 72.7 1.6
vertex -34.1 77.7 1.6
vertex -34.6 76.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 76.7 0
vertex -34.1 77.7 0
vertex -34.1 72.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 76.7 1.6
vertex -36.3 77.7 1.6
vertex -36.3 72.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.3 72.7 0
vertex -36.3 77.7 0
vertex -35.8 76.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.3 72.7 1.6
vertex -36.3 77.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -36.3 77.7 0
vertex -36.3 72.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 72.7 1.6
vertex -34.6 76.7 1.6
vertex -35.8 76.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 76.7 0
vertex -34.6 76.7 0
vertex -34.1 72.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.6 73.7 1.6
vertex -35.8 76.7 1.6
vertex -35.8 73.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 73.7 0
vertex -35.8 76.7 0
vertex -34.6 73.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.1 72.7 1.6
vertex -34.1 67.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.1 67.7 0
vertex -34.1 72.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 67.7 1.6
vertex -34.1 72.7 1.6
vertex -34.6 71.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 71.7 0
vertex -34.1 72.7 0
vertex -34.1 67.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 71.7 1.6
vertex -36.3 72.7 1.6
vertex -36.3 67.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.3 67.7 0
vertex -36.3 72.7 0
vertex -35.8 71.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.3 67.7 1.6
vertex -36.3 72.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -36.3 72.7 0
vertex -36.3 67.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 67.7 1.6
vertex -34.6 71.7 1.6
vertex -35.8 71.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 71.7 0
vertex -34.6 71.7 0
vertex -34.1 67.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.6 68.7 1.6
vertex -35.8 71.7 1.6
vertex -35.8 68.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 68.7 0
vertex -35.8 71.7 0
vertex -34.6 68.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.1 67.7 1.6
vertex -34.1 62.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.1 62.7 0
vertex -34.1 67.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 62.7 1.6
vertex -34.1 67.7 1.6
vertex -34.6 66.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 66.7 0
vertex -34.1 67.7 0
vertex -34.1 62.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 66.7 1.6
vertex -36.3 67.7 1.6
vertex -36.3 62.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.3 62.7 0
vertex -36.3 67.7 0
vertex -35.8 66.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.3 62.7 1.6
vertex -36.3 67.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -36.3 67.7 0
vertex -36.3 62.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 62.7 1.6
vertex -34.6 66.7 1.6
vertex -35.8 66.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 66.7 0
vertex -34.6 66.7 0
vertex -34.1 62.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.6 63.7 1.6
vertex -35.8 66.7 1.6
vertex -35.8 63.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 63.7 0
vertex -35.8 66.7 0
vertex -34.6 63.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.1 62.7 1.6
vertex -34.1 57.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.1 57.7 0
vertex -34.1 62.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 57.7 1.6
vertex -34.1 62.7 1.6
vertex -34.6 61.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 61.7 0
vertex -34.1 62.7 0
vertex -34.1 57.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 61.7 1.6
vertex -36.3 62.7 1.6
vertex -36.3 57.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.3 57.7 0
vertex -36.3 62.7 0
vertex -35.8 61.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.3 57.7 1.6
vertex -36.3 62.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -36.3 62.7 0
vertex -36.3 57.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 57.7 1.6
vertex -34.6 61.7 1.6
vertex -35.8 61.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 61.7 0
vertex -34.6 61.7 0
vertex -34.1 57.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.6 58.7 1.6
vertex -35.8 61.7 1.6
vertex -35.8 58.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 58.7 0
vertex -35.8 61.7 0
vertex -34.6 58.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.1 57.7 1.6
vertex -34.1 52.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.1 52.7 0
vertex -34.1 57.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 52.7 1.6
vertex -34.1 57.7 1.6
vertex -34.6 56.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 56.7 0
vertex -34.1 57.7 0
vertex -34.1 52.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 56.7 1.6
vertex -36.3 57.7 1.6
vertex -36.3 52.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.3 52.7 0
vertex -36.3 57.7 0
vertex -35.8 56.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.3 52.7 1.6
vertex -36.3 57.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -36.3 57.7 0
vertex -36.3 52.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 52.7 1.6
vertex -34.6 56.7 1.6
vertex -35.8 56.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 56.7 0
vertex -34.6 56.7 0
vertex -34.1 52.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.6 53.7 1.6
vertex -35.8 56.7 1.6
vertex -35.8 53.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 53.7 0
vertex -35.8 56.7 0
vertex -34.6 53.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.1 52.7 1.6
vertex -34.1 47.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.1 47.7 0
vertex -34.1 52.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 47.7 1.6
vertex -34.1 52.7 1.6
vertex -34.6 51.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 51.7 0
vertex -34.1 52.7 0
vertex -34.1 47.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 51.7 1.6
vertex -36.3 52.7 1.6
vertex -36.3 47.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.3 47.7 0
vertex -36.3 52.7 0
vertex -35.8 51.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.3 47.7 1.6
vertex -36.3 52.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -36.3 52.7 0
vertex -36.3 47.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 47.7 1.6
vertex -34.6 51.7 1.6
vertex -35.8 51.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 51.7 0
vertex -34.6 51.7 0
vertex -34.1 47.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.6 48.7 1.6
vertex -35.8 51.7 1.6
vertex -35.8 48.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 48.7 0
vertex -35.8 51.7 0
vertex -34.6 48.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.1 47.7 1.6
vertex -34.1 42.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.1 42.7 0
vertex -34.1 47.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 42.7 1.6
vertex -34.1 47.7 1.6
vertex -34.6 46.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 46.7 0
vertex -34.1 47.7 0
vertex -34.1 42.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 46.7 1.6
vertex -36.3 47.7 1.6
vertex -36.3 42.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.3 42.7 0
vertex -36.3 47.7 0
vertex -35.8 46.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.3 42.7 1.6
vertex -36.3 47.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -36.3 47.7 0
vertex -36.3 42.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 42.7 1.6
vertex -34.6 46.7 1.6
vertex -35.8 46.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 46.7 0
vertex -34.6 46.7 0
vertex -34.1 42.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.6 43.7 1.6
vertex -35.8 46.7 1.6
vertex -35.8 43.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 43.7 0
vertex -35.8 46.7 0
vertex -34.6 43.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.1 42.7 1.6
vertex -34.1 37.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.1 37.7 0
vertex -34.1 42.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 37.7 1.6
vertex -34.1 42.7 1.6
vertex -34.6 41.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 41.7 0
vertex -34.1 42.7 0
vertex -34.1 37.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 41.7 1.6
vertex -36.3 42.7 1.6
vertex -36.3 37.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.3 37.7 0
vertex -36.3 42.7 0
vertex -35.8 41.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.3 37.7 1.6
vertex -36.3 42.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -36.3 42.7 0
vertex -36.3 37.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.1 37.7 1.6
vertex -34.6 41.7 1.6
vertex -35.8 41.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 41.7 0
vertex -34.6 41.7 0
vertex -34.1 37.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.6 38.7 1.6
vertex -35.8 41.7 1.6
vertex -35.8 38.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 38.7 0
vertex -35.8 41.7 0
vertex -34.6 38.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.1 37.7 1.6
vertex -34.6 36.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.6 36.7 0
vertex -34.1 37.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 36.7 1.6
vertex -36.3 37.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -36.3 37.7 0
vertex -35.8 36.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -34.6 36.7 1.6
vertex -35.8 36.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 36.7 0
vertex -34.6 36.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.7 -5.1 1.6
vertex -35.8 36.7 1.6
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.7 -5.1 0
vertex -35.8 36.7 0
vertex -31.7 -5.1 0
endloop
endfacet
facet normal 0.86 0.51 0
outer loop
vertex -31.7 84.5 0
vertex -33.5 87.5 0
vertex -33.5 87.5 1.6
endloop
endfacet
facet normal 0.86 0.51 0
outer loop
vertex -31.7 84.5 0
vertex -33.5 87.5 1.6
vertex -31.7 84.5 1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -33.5 87.5 0
vertex -37 87.5 0
vertex -37 87.5 1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -33.5 87.5 0
vertex -37 87.5 1.6
vertex -33.5 87.5 1.6
endloop
endfacet
facet normal -0.87 0.49 0
outer loop
vertex -37 87.5 0
vertex -38.7 84.5 0
vertex -38.7 84.5 1.6
endloop
endfacet
facet normal -0.87 0.49 0
outer loop
vertex -37 87.5 0
vertex -38.7 84.5 1.6
vertex -37 87.5 1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -38.7 84.5 0
vertex -38.7 -5.1 0
vertex -38.7 -5.1 1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -38.7 84.5 0
vertex -38.7 -5.1 1.6
vertex -38.7 84.5 1.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -31.7 -5.1 0
vertex -31.7 84.5 0
vertex -31.7 84.5 1.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -31.7 -5.1 0
vertex -31.7 84.5 1.6
vertex -31.7 -5.1 1.6
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 82.7 1.6
vertex -34.6 83.7 1.6
vertex -34.6 83.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 82.7 1.6
vertex -34.6 83.7 0
vertex -34.1 82.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 83.7 1.6
vertex -35.8 83.7 1.6
vertex -35.8 83.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 83.7 1.6
vertex -35.8 83.7 0
vertex -34.6 83.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 83.7 1.6
vertex -36.3 82.7 1.6
vertex -36.3 82.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 83.7 1.6
vertex -36.3 82.7 0
vertex -35.8 83.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 82.7 1.6
vertex -35.8 81.7 1.6
vertex -35.8 81.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 82.7 1.6
vertex -35.8 81.7 0
vertex -36.3 82.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 81.7 1.6
vertex -34.6 81.7 1.6
vertex -34.6 81.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 81.7 1.6
vertex -34.6 81.7 0
vertex -35.8 81.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 81.7 1.6
vertex -34.1 82.7 1.6
vertex -34.1 82.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 81.7 1.6
vertex -34.1 82.7 0
vertex -34.6 81.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 77.7 1.6
vertex -34.6 78.7 1.6
vertex -34.6 78.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 77.7 1.6
vertex -34.6 78.7 0
vertex -34.1 77.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 78.7 1.6
vertex -35.8 78.7 1.6
vertex -35.8 78.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 78.7 1.6
vertex -35.8 78.7 0
vertex -34.6 78.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 78.7 1.6
vertex -36.3 77.7 1.6
vertex -36.3 77.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 78.7 1.6
vertex -36.3 77.7 0
vertex -35.8 78.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 77.7 1.6
vertex -35.8 76.7 1.6
vertex -35.8 76.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 77.7 1.6
vertex -35.8 76.7 0
vertex -36.3 77.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 76.7 1.6
vertex -34.6 76.7 1.6
vertex -34.6 76.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 76.7 1.6
vertex -34.6 76.7 0
vertex -35.8 76.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 76.7 1.6
vertex -34.1 77.7 1.6
vertex -34.1 77.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 76.7 1.6
vertex -34.1 77.7 0
vertex -34.6 76.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 72.7 1.6
vertex -34.6 73.7 1.6
vertex -34.6 73.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 72.7 1.6
vertex -34.6 73.7 0
vertex -34.1 72.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 73.7 1.6
vertex -35.8 73.7 1.6
vertex -35.8 73.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 73.7 1.6
vertex -35.8 73.7 0
vertex -34.6 73.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 73.7 1.6
vertex -36.3 72.7 1.6
vertex -36.3 72.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 73.7 1.6
vertex -36.3 72.7 0
vertex -35.8 73.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 72.7 1.6
vertex -35.8 71.7 1.6
vertex -35.8 71.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 72.7 1.6
vertex -35.8 71.7 0
vertex -36.3 72.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 71.7 1.6
vertex -34.6 71.7 1.6
vertex -34.6 71.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 71.7 1.6
vertex -34.6 71.7 0
vertex -35.8 71.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 71.7 1.6
vertex -34.1 72.7 1.6
vertex -34.1 72.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 71.7 1.6
vertex -34.1 72.7 0
vertex -34.6 71.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 67.7 1.6
vertex -34.6 68.7 1.6
vertex -34.6 68.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 67.7 1.6
vertex -34.6 68.7 0
vertex -34.1 67.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 68.7 1.6
vertex -35.8 68.7 1.6
vertex -35.8 68.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 68.7 1.6
vertex -35.8 68.7 0
vertex -34.6 68.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 68.7 1.6
vertex -36.3 67.7 1.6
vertex -36.3 67.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 68.7 1.6
vertex -36.3 67.7 0
vertex -35.8 68.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 67.7 1.6
vertex -35.8 66.7 1.6
vertex -35.8 66.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 67.7 1.6
vertex -35.8 66.7 0
vertex -36.3 67.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 66.7 1.6
vertex -34.6 66.7 1.6
vertex -34.6 66.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 66.7 1.6
vertex -34.6 66.7 0
vertex -35.8 66.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 66.7 1.6
vertex -34.1 67.7 1.6
vertex -34.1 67.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 66.7 1.6
vertex -34.1 67.7 0
vertex -34.6 66.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 62.7 1.6
vertex -34.6 63.7 1.6
vertex -34.6 63.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 62.7 1.6
vertex -34.6 63.7 0
vertex -34.1 62.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 63.7 1.6
vertex -35.8 63.7 1.6
vertex -35.8 63.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 63.7 1.6
vertex -35.8 63.7 0
vertex -34.6 63.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 63.7 1.6
vertex -36.3 62.7 1.6
vertex -36.3 62.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 63.7 1.6
vertex -36.3 62.7 0
vertex -35.8 63.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 62.7 1.6
vertex -35.8 61.7 1.6
vertex -35.8 61.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 62.7 1.6
vertex -35.8 61.7 0
vertex -36.3 62.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 61.7 1.6
vertex -34.6 61.7 1.6
vertex -34.6 61.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 61.7 1.6
vertex -34.6 61.7 0
vertex -35.8 61.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 61.7 1.6
vertex -34.1 62.7 1.6
vertex -34.1 62.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 61.7 1.6
vertex -34.1 62.7 0
vertex -34.6 61.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 57.7 1.6
vertex -34.6 58.7 1.6
vertex -34.6 58.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 57.7 1.6
vertex -34.6 58.7 0
vertex -34.1 57.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 58.7 1.6
vertex -35.8 58.7 1.6
vertex -35.8 58.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 58.7 1.6
vertex -35.8 58.7 0
vertex -34.6 58.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 58.7 1.6
vertex -36.3 57.7 1.6
vertex -36.3 57.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 58.7 1.6
vertex -36.3 57.7 0
vertex -35.8 58.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 57.7 1.6
vertex -35.8 56.7 1.6
vertex -35.8 56.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 57.7 1.6
vertex -35.8 56.7 0
vertex -36.3 57.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 56.7 1.6
vertex -34.6 56.7 1.6
vertex -34.6 56.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 56.7 1.6
vertex -34.6 56.7 0
vertex -35.8 56.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 56.7 1.6
vertex -34.1 57.7 1.6
vertex -34.1 57.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 56.7 1.6
vertex -34.1 57.7 0
vertex -34.6 56.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 52.7 1.6
vertex -34.6 53.7 1.6
vertex -34.6 53.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 52.7 1.6
vertex -34.6 53.7 0
vertex -34.1 52.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 53.7 1.6
vertex -35.8 53.7 1.6
vertex -35.8 53.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 53.7 1.6
vertex -35.8 53.7 0
vertex -34.6 53.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 53.7 1.6
vertex -36.3 52.7 1.6
vertex -36.3 52.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 53.7 1.6
vertex -36.3 52.7 0
vertex -35.8 53.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 52.7 1.6
vertex -35.8 51.7 1.6
vertex -35.8 51.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 52.7 1.6
vertex -35.8 51.7 0
vertex -36.3 52.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 51.7 1.6
vertex -34.6 51.7 1.6
vertex -34.6 51.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 51.7 1.6
vertex -34.6 51.7 0
vertex -35.8 51.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 51.7 1.6
vertex -34.1 52.7 1.6
vertex -34.1 52.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 51.7 1.6
vertex -34.1 52.7 0
vertex -34.6 51.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 47.7 1.6
vertex -34.6 48.7 1.6
vertex -34.6 48.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 47.7 1.6
vertex -34.6 48.7 0
vertex -34.1 47.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 48.7 1.6
vertex -35.8 48.7 1.6
vertex -35.8 48.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 48.7 1.6
vertex -35.8 48.7 0
vertex -34.6 48.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 48.7 1.6
vertex -36.3 47.7 1.6
vertex -36.3 47.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 48.7 1.6
vertex -36.3 47.7 0
vertex -35.8 48.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 47.7 1.6
vertex -35.8 46.7 1.6
vertex -35.8 46.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 47.7 1.6
vertex -35.8 46.7 0
vertex -36.3 47.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 46.7 1.6
vertex -34.6 46.7 1.6
vertex -34.6 46.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 46.7 1.6
vertex -34.6 46.7 0
vertex -35.8 46.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 46.7 1.6
vertex -34.1 47.7 1.6
vertex -34.1 47.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 46.7 1.6
vertex -34.1 47.7 0
vertex -34.6 46.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 42.7 1.6
vertex -34.6 43.7 1.6
vertex -34.6 43.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 42.7 1.6
vertex -34.6 43.7 0
vertex -34.1 42.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 43.7 1.6
vertex -35.8 43.7 1.6
vertex -35.8 43.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 43.7 1.6
vertex -35.8 43.7 0
vertex -34.6 43.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 43.7 1.6
vertex -36.3 42.7 1.6
vertex -36.3 42.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 43.7 1.6
vertex -36.3 42.7 0
vertex -35.8 43.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 42.7 1.6
vertex -35.8 41.7 1.6
vertex -35.8 41.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 42.7 1.6
vertex -35.8 41.7 0
vertex -36.3 42.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 41.7 1.6
vertex -34.6 41.7 1.6
vertex -34.6 41.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 41.7 1.6
vertex -34.6 41.7 0
vertex -35.8 41.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 41.7 1.6
vertex -34.1 42.7 1.6
vertex -34.1 42.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 41.7 1.6
vertex -34.1 42.7 0
vertex -34.6 41.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 37.7 1.6
vertex -34.6 38.7 1.6
vertex -34.6 38.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -34.1 37.7 1.6
vertex -34.6 38.7 0
vertex -34.1 37.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 38.7 1.6
vertex -35.8 38.7 1.6
vertex -35.8 38.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -34.6 38.7 1.6
vertex -35.8 38.7 0
vertex -34.6 38.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 38.7 1.6
vertex -36.3 37.7 1.6
vertex -36.3 37.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -35.8 38.7 1.6
vertex -36.3 37.7 0
vertex -35.8 38.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 37.7 1.6
vertex -35.8 36.7 1.6
vertex -35.8 36.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -36.3 37.7 1.6
vertex -35.8 36.7 0
vertex -36.3 37.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 36.7 1.6
vertex -34.6 36.7 1.6
vertex -34.6 36.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.8 36.7 1.6
vertex -34.6 36.7 0
vertex -35.8 36.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 36.7 1.6
vertex -34.1 37.7 1.6
vertex -34.1 37.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -34.6 36.7 1.6
vertex -34.1 37.7 0
vertex -34.6 36.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.9 1.9 3.2
vertex -34 4 3.2
vertex -36.4 4 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.4 4 1.6
vertex -34 4 1.6
vertex -32.9 1.9 1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.9 1.9 3.2
vertex -36.4 4 3.2
vertex -37.5 1.9 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -37.5 1.9 1.6
vertex -36.4 4 1.6
vertex -32.9 1.9 1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -34 4 1.6
vertex -36.4 4 1.6
vertex -36.4 4 3.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -34 4 1.6
vertex -36.4 4 3.2
vertex -34 4 3.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.9 77.7 3.2
vertex -34 79.7 3.2
vertex -36.4 79.7 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.4 79.7 1.6
vertex -34 79.7 1.6
vertex -32.9 77.7 1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.9 77.7 3.2
vertex -36.4 79.7 3.2
vertex -37.5 77.7 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -37.5 77.7 1.6
vertex -36.4 79.7 1.6
vertex -32.9 77.7 1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34 75.7 3.2
vertex -32.9 77.7 3.2
vertex -37.5 77.7 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -37.5 77.7 1.6
vertex -32.9 77.7 1.6
vertex -34 75.7 1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34 75.7 3.2
vertex -37.5 77.7 3.2
vertex -36.4 75.7 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.4 75.7 1.6
vertex -37.5 77.7 1.6
vertex -34 75.7 1.6
endloop
endfacet
facet normal 0.88 0.48 0
outer loop
vertex -32.9 77.7 1.6
vertex -34 79.7 1.6
vertex -34 79.7 3.2
endloop
endfacet
facet normal 0.88 0.48 0
outer loop
vertex -32.9 77.7 1.6
vertex -34 79.7 3.2
vertex -32.9 77.7 3.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -34 79.7 1.6
vertex -36.4 79.7 1.6
vertex -36.4 79.7 3.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -34 79.7 1.6
vertex -36.4 79.7 3.2
vertex -34 79.7 3.2
endloop
endfacet
facet normal -0.88 0.48 0
outer loop
vertex -36.4 79.7 1.6
vertex -37.5 77.7 1.6
vertex -37.5 77.7 3.2
endloop
endfacet
facet normal -0.88 0.48 0
outer loop
vertex -36.4 79.7 1.6
vertex -37.5 77.7 3.2
vertex -36.4 79.7 3.2
endloop
endfacet
facet normal -0.88 -0.48 0
outer loop
vertex -37.5 77.7 1.6
vertex -36.4 75.7 1.6
vertex -36.4 75.7 3.2
endloop
endfacet
facet normal -0.88 -0.48 0
outer loop
vertex -37.5 77.7 1.6
vertex -36.4 75.7 3.2
vertex -37.5 77.7 3.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -36.4 75.7 1.6
vertex -34 75.7 1.6
vertex -34 75.7 3.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -36.4 75.7 1.6
vertex -34 75.7 3.2
vertex -36.4 75.7 3.2
endloop
endfacet
facet normal 0.88 -0.48 0
outer loop
vertex -34 75.7 1.6
vertex -32.9 77.7 1.6
vertex -32.9 77.7 3.2
endloop
endfacet
facet normal 0.88 -0.48 0
outer loop
vertex -34 75.7 1.6
vertex -32.9 77.7 3.2
vertex -34 75.7 3.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 84.5 1.6
vertex 37 87.5 1.6
vertex 33.5 87.5 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 33.5 87.5 0
vertex 37 87.5 0
vertex 38.7 84.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 84.5 1.6
vertex 33.5 87.5 1.6
vertex 31.7 84.5 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 84.5 0
vertex 33.5 87.5 0
vertex 38.7 84.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 38.7 84.5 1.6
vertex 36.3 82.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.3 82.7 0
vertex 38.7 84.5 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 82.7 1.6
vertex 38.7 84.5 1.6
vertex 35.8 83.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 83.7 0
vertex 38.7 84.5 0
vertex 36.3 82.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.8 83.7 1.6
vertex 38.7 84.5 1.6
vertex 31.7 84.5 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 84.5 0
vertex 38.7 84.5 0
vertex 35.8 83.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 83.7 1.6
vertex 31.7 84.5 1.6
vertex 34.1 82.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.1 82.7 0
vertex 31.7 84.5 0
vertex 34.6 83.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.1 82.7 1.6
vertex 31.7 84.5 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 31.7 84.5 0
vertex 34.1 82.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 36.3 82.7 1.6
vertex 36.3 77.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.3 77.7 0
vertex 36.3 82.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 77.7 1.6
vertex 36.3 82.7 1.6
vertex 35.8 81.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 81.7 0
vertex 36.3 82.7 0
vertex 36.3 77.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 81.7 1.6
vertex 34.1 82.7 1.6
vertex 34.1 77.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.1 77.7 0
vertex 34.1 82.7 0
vertex 34.6 81.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.1 77.7 1.6
vertex 34.1 82.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.1 82.7 0
vertex 34.1 77.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 77.7 1.6
vertex 35.8 81.7 1.6
vertex 34.6 81.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 81.7 0
vertex 35.8 81.7 0
vertex 36.3 77.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.8 78.7 1.6
vertex 34.6 81.7 1.6
vertex 34.6 78.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 78.7 0
vertex 34.6 81.7 0
vertex 35.8 78.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 36.3 77.7 1.6
vertex 36.3 72.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.3 72.7 0
vertex 36.3 77.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 72.7 1.6
vertex 36.3 77.7 1.6
vertex 35.8 76.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 76.7 0
vertex 36.3 77.7 0
vertex 36.3 72.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 76.7 1.6
vertex 34.1 77.7 1.6
vertex 34.1 72.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.1 72.7 0
vertex 34.1 77.7 0
vertex 34.6 76.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.1 72.7 1.6
vertex 34.1 77.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.1 77.7 0
vertex 34.1 72.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 72.7 1.6
vertex 35.8 76.7 1.6
vertex 34.6 76.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 76.7 0
vertex 35.8 76.7 0
vertex 36.3 72.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.8 73.7 1.6
vertex 34.6 76.7 1.6
vertex 34.6 73.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 73.7 0
vertex 34.6 76.7 0
vertex 35.8 73.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 36.3 72.7 1.6
vertex 36.3 67.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.3 67.7 0
vertex 36.3 72.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 67.7 1.6
vertex 36.3 72.7 1.6
vertex 35.8 71.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 71.7 0
vertex 36.3 72.7 0
vertex 36.3 67.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 71.7 1.6
vertex 34.1 72.7 1.6
vertex 34.1 67.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.1 67.7 0
vertex 34.1 72.7 0
vertex 34.6 71.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.1 67.7 1.6
vertex 34.1 72.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.1 72.7 0
vertex 34.1 67.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 67.7 1.6
vertex 35.8 71.7 1.6
vertex 34.6 71.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 71.7 0
vertex 35.8 71.7 0
vertex 36.3 67.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.8 68.7 1.6
vertex 34.6 71.7 1.6
vertex 34.6 68.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 68.7 0
vertex 34.6 71.7 0
vertex 35.8 68.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 36.3 67.7 1.6
vertex 36.3 62.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.3 62.7 0
vertex 36.3 67.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 62.7 1.6
vertex 36.3 67.7 1.6
vertex 35.8 66.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 66.7 0
vertex 36.3 67.7 0
vertex 36.3 62.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 66.7 1.6
vertex 34.1 67.7 1.6
vertex 34.1 62.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.1 62.7 0
vertex 34.1 67.7 0
vertex 34.6 66.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.1 62.7 1.6
vertex 34.1 67.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.1 67.7 0
vertex 34.1 62.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 62.7 1.6
vertex 35.8 66.7 1.6
vertex 34.6 66.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 66.7 0
vertex 35.8 66.7 0
vertex 36.3 62.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.8 63.7 1.6
vertex 34.6 66.7 1.6
vertex 34.6 63.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 63.7 0
vertex 34.6 66.7 0
vertex 35.8 63.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 36.3 62.7 1.6
vertex 36.3 57.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.3 57.7 0
vertex 36.3 62.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 57.7 1.6
vertex 36.3 62.7 1.6
vertex 35.8 61.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 61.7 0
vertex 36.3 62.7 0
vertex 36.3 57.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 61.7 1.6
vertex 34.1 62.7 1.6
vertex 34.1 57.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.1 57.7 0
vertex 34.1 62.7 0
vertex 34.6 61.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.1 57.7 1.6
vertex 34.1 62.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.1 62.7 0
vertex 34.1 57.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 57.7 1.6
vertex 35.8 61.7 1.6
vertex 34.6 61.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 61.7 0
vertex 35.8 61.7 0
vertex 36.3 57.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.8 58.7 1.6
vertex 34.6 61.7 1.6
vertex 34.6 58.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 58.7 0
vertex 34.6 61.7 0
vertex 35.8 58.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 36.3 57.7 1.6
vertex 36.3 52.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.3 52.7 0
vertex 36.3 57.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 52.7 1.6
vertex 36.3 57.7 1.6
vertex 35.8 56.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 56.7 0
vertex 36.3 57.7 0
vertex 36.3 52.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 56.7 1.6
vertex 34.1 57.7 1.6
vertex 34.1 52.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.1 52.7 0
vertex 34.1 57.7 0
vertex 34.6 56.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.1 52.7 1.6
vertex 34.1 57.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.1 57.7 0
vertex 34.1 52.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 52.7 1.6
vertex 35.8 56.7 1.6
vertex 34.6 56.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 56.7 0
vertex 35.8 56.7 0
vertex 36.3 52.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.8 53.7 1.6
vertex 34.6 56.7 1.6
vertex 34.6 53.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 53.7 0
vertex 34.6 56.7 0
vertex 35.8 53.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 36.3 52.7 1.6
vertex 36.3 47.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.3 47.7 0
vertex 36.3 52.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 47.7 1.6
vertex 36.3 52.7 1.6
vertex 35.8 51.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 51.7 0
vertex 36.3 52.7 0
vertex 36.3 47.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 51.7 1.6
vertex 34.1 52.7 1.6
vertex 34.1 47.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.1 47.7 0
vertex 34.1 52.7 0
vertex 34.6 51.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.1 47.7 1.6
vertex 34.1 52.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.1 52.7 0
vertex 34.1 47.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 47.7 1.6
vertex 35.8 51.7 1.6
vertex 34.6 51.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 51.7 0
vertex 35.8 51.7 0
vertex 36.3 47.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.8 48.7 1.6
vertex 34.6 51.7 1.6
vertex 34.6 48.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 48.7 0
vertex 34.6 51.7 0
vertex 35.8 48.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 36.3 47.7 1.6
vertex 36.3 42.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.3 42.7 0
vertex 36.3 47.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 42.7 1.6
vertex 36.3 47.7 1.6
vertex 35.8 46.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 46.7 0
vertex 36.3 47.7 0
vertex 36.3 42.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 46.7 1.6
vertex 34.1 47.7 1.6
vertex 34.1 42.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.1 42.7 0
vertex 34.1 47.7 0
vertex 34.6 46.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.1 42.7 1.6
vertex 34.1 47.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.1 47.7 0
vertex 34.1 42.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 42.7 1.6
vertex 35.8 46.7 1.6
vertex 34.6 46.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 46.7 0
vertex 35.8 46.7 0
vertex 36.3 42.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.8 43.7 1.6
vertex 34.6 46.7 1.6
vertex 34.6 43.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 43.7 0
vertex 34.6 46.7 0
vertex 35.8 43.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 36.3 42.7 1.6
vertex 36.3 37.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.3 37.7 0
vertex 36.3 42.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 37.7 1.6
vertex 36.3 42.7 1.6
vertex 35.8 41.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 41.7 0
vertex 36.3 42.7 0
vertex 36.3 37.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 41.7 1.6
vertex 34.1 42.7 1.6
vertex 34.1 37.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.1 37.7 0
vertex 34.1 42.7 0
vertex 34.6 41.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.1 37.7 1.6
vertex 34.1 42.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.1 42.7 0
vertex 34.1 37.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.3 37.7 1.6
vertex 35.8 41.7 1.6
vertex 34.6 41.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 41.7 0
vertex 35.8 41.7 0
vertex 36.3 37.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.8 38.7 1.6
vertex 34.6 41.7 1.6
vertex 34.6 38.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 38.7 0
vertex 34.6 41.7 0
vertex 35.8 38.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 36.3 37.7 1.6
vertex 35.8 36.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.8 36.7 0
vertex 36.3 37.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 34.6 36.7 1.6
vertex 34.1 37.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.1 37.7 0
vertex 34.6 36.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 35.8 36.7 1.6
vertex 34.6 36.7 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34.6 36.7 0
vertex 35.8 36.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.7 -5.1 1.6
vertex 34.6 36.7 1.6
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -5.1 0
vertex 34.6 36.7 0
vertex 38.7 -5.1 0
endloop
endfacet
facet normal 0.87 0.49 0
outer loop
vertex 38.7 84.5 0
vertex 37 87.5 0
vertex 37 87.5 1.6
endloop
endfacet
facet normal 0.87 0.49 0
outer loop
vertex 38.7 84.5 0
vertex 37 87.5 1.6
vertex 38.7 84.5 1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 37 87.5 0
vertex 33.5 87.5 0
vertex 33.5 87.5 1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 37 87.5 0
vertex 33.5 87.5 1.6
vertex 37 87.5 1.6
endloop
endfacet
facet normal -0.86 0.51 0
outer loop
vertex 33.5 87.5 0
vertex 31.7 84.5 0
vertex 31.7 84.5 1.6
endloop
endfacet
facet normal -0.86 0.51 0
outer loop
vertex 33.5 87.5 0
vertex 31.7 84.5 1.6
vertex 33.5 87.5 1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 31.7 84.5 0
vertex 31.7 -5.1 0
vertex 31.7 -5.1 1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 31.7 84.5 0
vertex 31.7 -5.1 1.6
vertex 31.7 84.5 1.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 38.7 -5.1 0
vertex 38.7 84.5 0
vertex 38.7 84.5 1.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 38.7 -5.1 0
vertex 38.7 84.5 1.6
vertex 38.7 -5.1 1.6
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 82.7 1.6
vertex 35.8 83.7 1.6
vertex 35.8 83.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 82.7 1.6
vertex 35.8 83.7 0
vertex 36.3 82.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 83.7 1.6
vertex 34.6 83.7 1.6
vertex 34.6 83.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 83.7 1.6
vertex 34.6 83.7 0
vertex 35.8 83.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 83.7 1.6
vertex 34.1 82.7 1.6
vertex 34.1 82.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 83.7 1.6
vertex 34.1 82.7 0
vertex 34.6 83.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 82.7 1.6
vertex 34.6 81.7 1.6
vertex 34.6 81.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 82.7 1.6
vertex 34.6 81.7 0
vertex 34.1 82.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 81.7 1.6
vertex 35.8 81.7 1.6
vertex 35.8 81.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 81.7 1.6
vertex 35.8 81.7 0
vertex 34.6 81.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 81.7 1.6
vertex 36.3 82.7 1.6
vertex 36.3 82.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 81.7 1.6
vertex 36.3 82.7 0
vertex 35.8 81.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 77.7 1.6
vertex 35.8 78.7 1.6
vertex 35.8 78.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 77.7 1.6
vertex 35.8 78.7 0
vertex 36.3 77.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 78.7 1.6
vertex 34.6 78.7 1.6
vertex 34.6 78.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 78.7 1.6
vertex 34.6 78.7 0
vertex 35.8 78.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 78.7 1.6
vertex 34.1 77.7 1.6
vertex 34.1 77.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 78.7 1.6
vertex 34.1 77.7 0
vertex 34.6 78.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 77.7 1.6
vertex 34.6 76.7 1.6
vertex 34.6 76.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 77.7 1.6
vertex 34.6 76.7 0
vertex 34.1 77.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 76.7 1.6
vertex 35.8 76.7 1.6
vertex 35.8 76.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 76.7 1.6
vertex 35.8 76.7 0
vertex 34.6 76.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 76.7 1.6
vertex 36.3 77.7 1.6
vertex 36.3 77.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 76.7 1.6
vertex 36.3 77.7 0
vertex 35.8 76.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 72.7 1.6
vertex 35.8 73.7 1.6
vertex 35.8 73.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 72.7 1.6
vertex 35.8 73.7 0
vertex 36.3 72.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 73.7 1.6
vertex 34.6 73.7 1.6
vertex 34.6 73.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 73.7 1.6
vertex 34.6 73.7 0
vertex 35.8 73.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 73.7 1.6
vertex 34.1 72.7 1.6
vertex 34.1 72.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 73.7 1.6
vertex 34.1 72.7 0
vertex 34.6 73.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 72.7 1.6
vertex 34.6 71.7 1.6
vertex 34.6 71.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 72.7 1.6
vertex 34.6 71.7 0
vertex 34.1 72.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 71.7 1.6
vertex 35.8 71.7 1.6
vertex 35.8 71.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 71.7 1.6
vertex 35.8 71.7 0
vertex 34.6 71.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 71.7 1.6
vertex 36.3 72.7 1.6
vertex 36.3 72.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 71.7 1.6
vertex 36.3 72.7 0
vertex 35.8 71.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 67.7 1.6
vertex 35.8 68.7 1.6
vertex 35.8 68.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 67.7 1.6
vertex 35.8 68.7 0
vertex 36.3 67.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 68.7 1.6
vertex 34.6 68.7 1.6
vertex 34.6 68.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 68.7 1.6
vertex 34.6 68.7 0
vertex 35.8 68.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 68.7 1.6
vertex 34.1 67.7 1.6
vertex 34.1 67.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 68.7 1.6
vertex 34.1 67.7 0
vertex 34.6 68.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 67.7 1.6
vertex 34.6 66.7 1.6
vertex 34.6 66.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 67.7 1.6
vertex 34.6 66.7 0
vertex 34.1 67.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 66.7 1.6
vertex 35.8 66.7 1.6
vertex 35.8 66.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 66.7 1.6
vertex 35.8 66.7 0
vertex 34.6 66.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 66.7 1.6
vertex 36.3 67.7 1.6
vertex 36.3 67.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 66.7 1.6
vertex 36.3 67.7 0
vertex 35.8 66.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 62.7 1.6
vertex 35.8 63.7 1.6
vertex 35.8 63.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 62.7 1.6
vertex 35.8 63.7 0
vertex 36.3 62.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 63.7 1.6
vertex 34.6 63.7 1.6
vertex 34.6 63.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 63.7 1.6
vertex 34.6 63.7 0
vertex 35.8 63.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 63.7 1.6
vertex 34.1 62.7 1.6
vertex 34.1 62.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 63.7 1.6
vertex 34.1 62.7 0
vertex 34.6 63.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 62.7 1.6
vertex 34.6 61.7 1.6
vertex 34.6 61.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 62.7 1.6
vertex 34.6 61.7 0
vertex 34.1 62.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 61.7 1.6
vertex 35.8 61.7 1.6
vertex 35.8 61.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 61.7 1.6
vertex 35.8 61.7 0
vertex 34.6 61.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 61.7 1.6
vertex 36.3 62.7 1.6
vertex 36.3 62.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 61.7 1.6
vertex 36.3 62.7 0
vertex 35.8 61.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 57.7 1.6
vertex 35.8 58.7 1.6
vertex 35.8 58.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 57.7 1.6
vertex 35.8 58.7 0
vertex 36.3 57.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 58.7 1.6
vertex 34.6 58.7 1.6
vertex 34.6 58.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 58.7 1.6
vertex 34.6 58.7 0
vertex 35.8 58.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 58.7 1.6
vertex 34.1 57.7 1.6
vertex 34.1 57.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 58.7 1.6
vertex 34.1 57.7 0
vertex 34.6 58.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 57.7 1.6
vertex 34.6 56.7 1.6
vertex 34.6 56.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 57.7 1.6
vertex 34.6 56.7 0
vertex 34.1 57.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 56.7 1.6
vertex 35.8 56.7 1.6
vertex 35.8 56.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 56.7 1.6
vertex 35.8 56.7 0
vertex 34.6 56.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 56.7 1.6
vertex 36.3 57.7 1.6
vertex 36.3 57.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 56.7 1.6
vertex 36.3 57.7 0
vertex 35.8 56.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 52.7 1.6
vertex 35.8 53.7 1.6
vertex 35.8 53.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 52.7 1.6
vertex 35.8 53.7 0
vertex 36.3 52.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 53.7 1.6
vertex 34.6 53.7 1.6
vertex 34.6 53.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 53.7 1.6
vertex 34.6 53.7 0
vertex 35.8 53.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 53.7 1.6
vertex 34.1 52.7 1.6
vertex 34.1 52.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 53.7 1.6
vertex 34.1 52.7 0
vertex 34.6 53.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 52.7 1.6
vertex 34.6 51.7 1.6
vertex 34.6 51.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 52.7 1.6
vertex 34.6 51.7 0
vertex 34.1 52.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 51.7 1.6
vertex 35.8 51.7 1.6
vertex 35.8 51.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 51.7 1.6
vertex 35.8 51.7 0
vertex 34.6 51.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 51.7 1.6
vertex 36.3 52.7 1.6
vertex 36.3 52.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 51.7 1.6
vertex 36.3 52.7 0
vertex 35.8 51.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 47.7 1.6
vertex 35.8 48.7 1.6
vertex 35.8 48.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 47.7 1.6
vertex 35.8 48.7 0
vertex 36.3 47.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 48.7 1.6
vertex 34.6 48.7 1.6
vertex 34.6 48.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 48.7 1.6
vertex 34.6 48.7 0
vertex 35.8 48.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 48.7 1.6
vertex 34.1 47.7 1.6
vertex 34.1 47.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 48.7 1.6
vertex 34.1 47.7 0
vertex 34.6 48.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 47.7 1.6
vertex 34.6 46.7 1.6
vertex 34.6 46.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 47.7 1.6
vertex 34.6 46.7 0
vertex 34.1 47.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 46.7 1.6
vertex 35.8 46.7 1.6
vertex 35.8 46.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 46.7 1.6
vertex 35.8 46.7 0
vertex 34.6 46.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 46.7 1.6
vertex 36.3 47.7 1.6
vertex 36.3 47.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 46.7 1.6
vertex 36.3 47.7 0
vertex 35.8 46.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 42.7 1.6
vertex 35.8 43.7 1.6
vertex 35.8 43.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 42.7 1.6
vertex 35.8 43.7 0
vertex 36.3 42.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 43.7 1.6
vertex 34.6 43.7 1.6
vertex 34.6 43.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 43.7 1.6
vertex 34.6 43.7 0
vertex 35.8 43.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 43.7 1.6
vertex 34.1 42.7 1.6
vertex 34.1 42.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 43.7 1.6
vertex 34.1 42.7 0
vertex 34.6 43.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 42.7 1.6
vertex 34.6 41.7 1.6
vertex 34.6 41.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 42.7 1.6
vertex 34.6 41.7 0
vertex 34.1 42.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 41.7 1.6
vertex 35.8 41.7 1.6
vertex 35.8 41.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 41.7 1.6
vertex 35.8 41.7 0
vertex 34.6 41.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 41.7 1.6
vertex 36.3 42.7 1.6
vertex 36.3 42.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 41.7 1.6
vertex 36.3 42.7 0
vertex 35.8 41.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 37.7 1.6
vertex 35.8 38.7 1.6
vertex 35.8 38.7 0
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex 36.3 37.7 1.6
vertex 35.8 38.7 0
vertex 36.3 37.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 38.7 1.6
vertex 34.6 38.7 1.6
vertex 34.6 38.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35.8 38.7 1.6
vertex 34.6 38.7 0
vertex 35.8 38.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 38.7 1.6
vertex 34.1 37.7 1.6
vertex 34.1 37.7 0
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex 34.6 38.7 1.6
vertex 34.1 37.7 0
vertex 34.6 38.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 37.7 1.6
vertex 34.6 36.7 1.6
vertex 34.6 36.7 0
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex 34.1 37.7 1.6
vertex 34.6 36.7 0
vertex 34.1 37.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 36.7 1.6
vertex 35.8 36.7 1.6
vertex 35.8 36.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 34.6 36.7 1.6
vertex 35.8 36.7 0
vertex 34.6 36.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 36.7 1.6
vertex 36.3 37.7 1.6
vertex 36.3 37.7 0
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 35.8 36.7 1.6
vertex 36.3 37.7 0
vertex 35.8 36.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.5 1.9 3.2
vertex 36.4 4 3.2
vertex 34 4 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34 4 1.6
vertex 36.4 4 1.6
vertex 37.5 1.9 1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.5 1.9 3.2
vertex 34 4 3.2
vertex 32.9 1.9 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 32.9 1.9 1.6
vertex 34 4 1.6
vertex 37.5 1.9 1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 36.4 4 1.6
vertex 34 4 1.6
vertex 34 4 3.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 36.4 4 1.6
vertex 34 4 3.2
vertex 36.4 4 3.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.5 77.7 3.2
vertex 36.4 79.7 3.2
vertex 34 79.7 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34 79.7 1.6
vertex 36.4 79.7 1.6
vertex 37.5 77.7 1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.5 77.7 3.2
vertex 34 79.7 3.2
vertex 32.9 77.7 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 32.9 77.7 1.6
vertex 34 79.7 1.6
vertex 37.5 77.7 1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.4 75.7 3.2
vertex 37.5 77.7 3.2
vertex 32.9 77.7 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 32.9 77.7 1.6
vertex 37.5 77.7 1.6
vertex 36.4 75.7 1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.4 75.7 3.2
vertex 32.9 77.7 3.2
vertex 34 75.7 3.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 34 75.7 1.6
vertex 32.9 77.7 1.6
vertex 36.4 75.7 1.6
endloop
endfacet
facet normal 0.88 0.48 0
outer loop
vertex 37.5 77.7 1.6
vertex 36.4 79.7 1.6
vertex 36.4 79.7 3.2
endloop
endfacet
facet normal 0.88 0.48 0
outer loop
vertex 37.5 77.7 1.6
vertex 36.4 79.7 3.2
vertex 37.5 77.7 3.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 36.4 79.7 1.6
vertex 34 79.7 1.6
vertex 34 79.7 3.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 36.4 79.7 1.6
vertex 34 79.7 3.2
vertex 36.4 79.7 3.2
endloop
endfacet
facet normal -0.88 0.48 0
outer loop
vertex 34 79.7 1.6
vertex 32.9 77.7 1.6
vertex 32.9 77.7 3.2
endloop
endfacet
facet normal -0.88 0.48 0
outer loop
vertex 34 79.7 1.6
vertex 32.9 77.7 3.2
vertex 34 79.7 3.2
endloop
endfacet
facet normal -0.88 -0.48 0
outer loop
vertex 32.9 77.7 1.6
vertex 34 75.7 1.6
vertex 34 75.7 3.2
endloop
endfacet
facet normal -0.88 -0.48 0
outer loop
vertex 32.9 77.7 1.6
vertex 34 75.7 3.2
vertex 32.9 77.7 3.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 34 75.7 1.6
vertex 36.4 75.7 1.6
vertex 36.4 75.7 3.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 34 75.7 1.6
vertex 36.4 75.7 3.2
vertex 34 75.7 3.2
endloop
endfacet
facet normal 0.88 -0.48 0
outer loop
vertex 36.4 75.7 1.6
vertex 37.5 77.7 1.6
vertex 37.5 77.7 3.2
endloop
endfacet
facet normal 0.88 -0.48 0
outer loop
vertex 36.4 75.7 1.6
vertex 37.5 77.7 3.2
vertex 36.4 75.7 3.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -37.6 74.6 -1.7
vertex -37.6 74.6 -0.1
vertex -37.6 87.3 -0.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -37.6 74.6 -1.7
vertex -37.6 87.3 -0.1
vertex -37.6 87.3 -1.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -37.6 87.3 -1.7
vertex -37.6 87.3 -0.1
vertex 37.4 87.3 -0.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -37.6 87.3 -1.7
vertex 37.4 87.3 -0.1
vertex 37.4 87.3 -1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 37.4 87.3 -1.7
vertex 37.4 87.3 -0.1
vertex 37.4 74.6 -0.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 37.4 87.3 -1.7
vertex 37.4 74.6 -0.1
vertex 37.4 74.6 -1.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 37.4 74.6 -1.7
vertex 37.4 74.6 -0.1
vertex -37.6 74.6 -0.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 37.4 74.6 -1.7
vertex -37.6 74.6 -0.1
vertex -37.6 74.6 -1.7
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -37.6 87.3 -1.7
vertex 37.4 87.3 -1.7
vertex 37.4 74.6 -1.7
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -37.6 87.3 -1.7
vertex 37.4 74.6 -1.7
vertex -37.6 74.6 -1.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.4 87.3 -0.1
vertex -37.6 87.3 -0.1
vertex -37.6 74.6 -0.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.4 87.3 -0.1
vertex -37.6 74.6 -0.1
vertex 37.4 74.6 -0.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -35.2 83.2 -3.1
vertex -35.2 83.2 -1.7
vertex -35.2 86 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -35.2 83.2 -3.1
vertex -35.2 86 -1.7
vertex -35.2 86 -3.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.2 86 -3.1
vertex -35.2 86 -1.7
vertex -31.6 86 -1.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35.2 86 -3.1
vertex -31.6 86 -1.7
vertex -31.6 86 -3.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -31.6 86 -3.1
vertex -31.6 86 -1.7
vertex -31.6 83.2 -1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -31.6 86 -3.1
vertex -31.6 83.2 -1.7
vertex -31.6 83.2 -3.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -31.6 83.2 -3.1
vertex -31.6 83.2 -1.7
vertex -35.2 83.2 -1.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -31.6 83.2 -3.1
vertex -35.2 83.2 -1.7
vertex -35.2 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.2 86 -3.1
vertex -31.6 86 -3.1
vertex -31.6 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.2 86 -3.1
vertex -31.6 83.2 -3.1
vertex -35.2 83.2 -3.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.6 86 -1.7
vertex -35.2 86 -1.7
vertex -35.2 83.2 -1.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.6 86 -1.7
vertex -35.2 83.2 -1.7
vertex -31.6 83.2 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -25.7 83.2 -3.1
vertex -25.7 83.2 -1.7
vertex -25.7 86 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -25.7 83.2 -3.1
vertex -25.7 86 -1.7
vertex -25.7 86 -3.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -25.7 86 -3.1
vertex -25.7 86 -1.7
vertex -22.1 86 -1.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -25.7 86 -3.1
vertex -22.1 86 -1.7
vertex -22.1 86 -3.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -22.1 86 -3.1
vertex -22.1 86 -1.7
vertex -22.1 83.2 -1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -22.1 86 -3.1
vertex -22.1 83.2 -1.7
vertex -22.1 83.2 -3.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -22.1 83.2 -3.1
vertex -22.1 83.2 -1.7
vertex -25.7 83.2 -1.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -22.1 83.2 -3.1
vertex -25.7 83.2 -1.7
vertex -25.7 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -25.7 86 -3.1
vertex -22.1 86 -3.1
vertex -22.1 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -25.7 86 -3.1
vertex -22.1 83.2 -3.1
vertex -25.7 83.2 -3.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -22.1 86 -1.7
vertex -25.7 86 -1.7
vertex -25.7 83.2 -1.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -22.1 86 -1.7
vertex -25.7 83.2 -1.7
vertex -22.1 83.2 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -16.2 83.2 -3.1
vertex -16.2 83.2 -1.7
vertex -16.2 86 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -16.2 83.2 -3.1
vertex -16.2 86 -1.7
vertex -16.2 86 -3.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -16.2 86 -3.1
vertex -16.2 86 -1.7
vertex -12.6 86 -1.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -16.2 86 -3.1
vertex -12.6 86 -1.7
vertex -12.6 86 -3.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -12.6 86 -3.1
vertex -12.6 86 -1.7
vertex -12.6 83.2 -1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -12.6 86 -3.1
vertex -12.6 83.2 -1.7
vertex -12.6 83.2 -3.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -12.6 83.2 -3.1
vertex -12.6 83.2 -1.7
vertex -16.2 83.2 -1.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -12.6 83.2 -3.1
vertex -16.2 83.2 -1.7
vertex -16.2 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -16.2 86 -3.1
vertex -12.6 86 -3.1
vertex -12.6 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -16.2 86 -3.1
vertex -12.6 83.2 -3.1
vertex -16.2 83.2 -3.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12.6 86 -1.7
vertex -16.2 86 -1.7
vertex -16.2 83.2 -1.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12.6 86 -1.7
vertex -16.2 83.2 -1.7
vertex -12.6 83.2 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -6.7 83.2 -3.1
vertex -6.7 83.2 -1.7
vertex -6.7 86 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -6.7 83.2 -3.1
vertex -6.7 86 -1.7
vertex -6.7 86 -3.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -6.7 86 -3.1
vertex -6.7 86 -1.7
vertex -3.1 86 -1.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -6.7 86 -3.1
vertex -3.1 86 -1.7
vertex -3.1 86 -3.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -3.1 86 -3.1
vertex -3.1 86 -1.7
vertex -3.1 83.2 -1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -3.1 86 -3.1
vertex -3.1 83.2 -1.7
vertex -3.1 83.2 -3.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -3.1 83.2 -3.1
vertex -3.1 83.2 -1.7
vertex -6.7 83.2 -1.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -3.1 83.2 -3.1
vertex -6.7 83.2 -1.7
vertex -6.7 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -6.7 86 -3.1
vertex -3.1 86 -3.1
vertex -3.1 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -6.7 86 -3.1
vertex -3.1 83.2 -3.1
vertex -6.7 83.2 -3.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -3.1 86 -1.7
vertex -6.7 86 -1.7
vertex -6.7 83.2 -1.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -3.1 86 -1.7
vertex -6.7 83.2 -1.7
vertex -3.1 83.2 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 2.9 83.2 -3.1
vertex 2.9 83.2 -1.7
vertex 2.9 86 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 2.9 83.2 -3.1
vertex 2.9 86 -1.7
vertex 2.9 86 -3.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 2.9 86 -3.1
vertex 2.9 86 -1.7
vertex 6.5 86 -1.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 2.9 86 -3.1
vertex 6.5 86 -1.7
vertex 6.5 86 -3.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 6.5 86 -3.1
vertex 6.5 86 -1.7
vertex 6.5 83.2 -1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 6.5 86 -3.1
vertex 6.5 83.2 -1.7
vertex 6.5 83.2 -3.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 6.5 83.2 -3.1
vertex 6.5 83.2 -1.7
vertex 2.9 83.2 -1.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 6.5 83.2 -3.1
vertex 2.9 83.2 -1.7
vertex 2.9 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 2.9 86 -3.1
vertex 6.5 86 -3.1
vertex 6.5 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 2.9 86 -3.1
vertex 6.5 83.2 -3.1
vertex 2.9 83.2 -3.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.5 86 -1.7
vertex 2.9 86 -1.7
vertex 2.9 83.2 -1.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.5 86 -1.7
vertex 2.9 83.2 -1.7
vertex 6.5 83.2 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 12.4 83.2 -3.1
vertex 12.4 83.2 -1.7
vertex 12.4 86 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 12.4 83.2 -3.1
vertex 12.4 86 -1.7
vertex 12.4 86 -3.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 12.4 86 -3.1
vertex 12.4 86 -1.7
vertex 16 86 -1.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 12.4 86 -3.1
vertex 16 86 -1.7
vertex 16 86 -3.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 16 86 -3.1
vertex 16 86 -1.7
vertex 16 83.2 -1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 16 86 -3.1
vertex 16 83.2 -1.7
vertex 16 83.2 -3.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 16 83.2 -3.1
vertex 16 83.2 -1.7
vertex 12.4 83.2 -1.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 16 83.2 -3.1
vertex 12.4 83.2 -1.7
vertex 12.4 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.4 86 -3.1
vertex 16 86 -3.1
vertex 16 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.4 86 -3.1
vertex 16 83.2 -3.1
vertex 12.4 83.2 -3.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16 86 -1.7
vertex 12.4 86 -1.7
vertex 12.4 83.2 -1.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16 86 -1.7
vertex 12.4 83.2 -1.7
vertex 16 83.2 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 21.9 83.2 -3.1
vertex 21.9 83.2 -1.7
vertex 21.9 86 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 21.9 83.2 -3.1
vertex 21.9 86 -1.7
vertex 21.9 86 -3.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 21.9 86 -3.1
vertex 21.9 86 -1.7
vertex 25.5 86 -1.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 21.9 86 -3.1
vertex 25.5 86 -1.7
vertex 25.5 86 -3.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 25.5 86 -3.1
vertex 25.5 86 -1.7
vertex 25.5 83.2 -1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 25.5 86 -3.1
vertex 25.5 83.2 -1.7
vertex 25.5 83.2 -3.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 25.5 83.2 -3.1
vertex 25.5 83.2 -1.7
vertex 21.9 83.2 -1.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 25.5 83.2 -3.1
vertex 21.9 83.2 -1.7
vertex 21.9 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 21.9 86 -3.1
vertex 25.5 86 -3.1
vertex 25.5 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 21.9 86 -3.1
vertex 25.5 83.2 -3.1
vertex 21.9 83.2 -3.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.5 86 -1.7
vertex 21.9 86 -1.7
vertex 21.9 83.2 -1.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.5 86 -1.7
vertex 21.9 83.2 -1.7
vertex 25.5 83.2 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 31.4 83.2 -3.1
vertex 31.4 83.2 -1.7
vertex 31.4 86 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 31.4 83.2 -3.1
vertex 31.4 86 -1.7
vertex 31.4 86 -3.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 31.4 86 -3.1
vertex 31.4 86 -1.7
vertex 35 86 -1.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 31.4 86 -3.1
vertex 35 86 -1.7
vertex 35 86 -3.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 35 86 -3.1
vertex 35 86 -1.7
vertex 35 83.2 -1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 35 86 -3.1
vertex 35 83.2 -1.7
vertex 35 83.2 -3.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 83.2 -3.1
vertex 35 83.2 -1.7
vertex 31.4 83.2 -1.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 83.2 -3.1
vertex 31.4 83.2 -1.7
vertex 31.4 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.4 86 -3.1
vertex 35 86 -3.1
vertex 35 83.2 -3.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.4 86 -3.1
vertex 35 83.2 -3.1
vertex 31.4 83.2 -3.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 86 -1.7
vertex 31.4 86 -1.7
vertex 31.4 83.2 -1.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 86 -1.7
vertex 31.4 83.2 -1.7
vertex 35 83.2 -1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -10.2 77.8 0
vertex -10.2 77.8 2.5
vertex -10.2 80.2 2.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -10.2 77.8 0
vertex -10.2 80.2 2.5
vertex -10.2 80.2 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -10.2 80.2 0
vertex -10.2 80.2 2.5
vertex 17.6 80.2 2.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -10.2 80.2 0
vertex 17.6 80.2 2.5
vertex 17.6 80.2 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 17.6 80.2 0
vertex 17.6 80.2 2.5
vertex 17.6 77.8 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 17.6 80.2 0
vertex 17.6 77.8 2.5
vertex 17.6 77.8 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 17.6 77.8 0
vertex 17.6 77.8 2.5
vertex -10.2 77.8 2.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 17.6 77.8 0
vertex -10.2 77.8 2.5
vertex -10.2 77.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -10.2 80.2 0
vertex 17.6 80.2 0
vertex 17.6 77.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -10.2 80.2 0
vertex 17.6 77.8 0
vertex -10.2 77.8 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.6 80.2 2.5
vertex -10.2 80.2 2.5
vertex -10.2 77.8 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.6 80.2 2.5
vertex -10.2 77.8 2.5
vertex 17.6 77.8 2.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 10.2 3.3 2.5
vertex 10.2 3.3 16.5
vertex 10.2 5.8 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 10.2 3.3 2.5
vertex 10.2 5.8 16.5
vertex 10.2 5.8 2.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 10.2 5.8 2.5
vertex 10.2 5.8 16.5
vertex 19.2 5.8 16.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 10.2 5.8 2.5
vertex 19.2 5.8 16.5
vertex 19.2 5.8 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 19.2 5.8 2.5
vertex 19.2 5.8 16.5
vertex 19.2 3.3 16.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 19.2 5.8 2.5
vertex 19.2 3.3 16.5
vertex 19.2 3.3 2.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 19.2 3.3 2.5
vertex 19.2 3.3 16.5
vertex 10.2 3.3 16.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 19.2 3.3 2.5
vertex 10.2 3.3 16.5
vertex 10.2 3.3 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10.2 5.8 2.5
vertex 19.2 5.8 2.5
vertex 19.2 3.3 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10.2 5.8 2.5
vertex 19.2 3.3 2.5
vertex 10.2 3.3 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19.2 5.8 16.5
vertex 10.2 5.8 16.5
vertex 10.2 3.3 16.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19.2 5.8 16.5
vertex 10.2 3.3 16.5
vertex 19.2 3.3 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 11.9 77.8 2.5
vertex 11.9 77.8 16.5
vertex 11.9 80.2 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 11.9 77.8 2.5
vertex 11.9 80.2 16.5
vertex 11.9 80.2 2.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 11.9 80.2 2.5
vertex 11.9 80.2 16.5
vertex 20.9 80.2 16.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 11.9 80.2 2.5
vertex 20.9 80.2 16.5
vertex 20.9 80.2 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 20.9 80.2 2.5
vertex 20.9 80.2 16.5
vertex 20.9 77.8 16.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 20.9 80.2 2.5
vertex 20.9 77.8 16.5
vertex 20.9 77.8 2.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 20.9 77.8 2.5
vertex 20.9 77.8 16.5
vertex 11.9 77.8 16.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 20.9 77.8 2.5
vertex 11.9 77.8 16.5
vertex 11.9 77.8 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 11.9 80.2 2.5
vertex 20.9 80.2 2.5
vertex 20.9 77.8 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 11.9 80.2 2.5
vertex 20.9 77.8 2.5
vertex 11.9 77.8 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 20.9 80.2 16.5
vertex 11.9 80.2 16.5
vertex 11.9 77.8 16.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 20.9 80.2 16.5
vertex 11.9 77.8 16.5
vertex 20.9 77.8 16.5
endloop
endfacet
facet normal -0.99 -0.14 0.07
outer loop
vertex 15.1 5.5 16.1
vertex 15.4 3.7 16.7
vertex 15.5 5.6 21.6
endloop
endfacet
facet normal -0.97 -0.24 0.07
outer loop
vertex 15.1 5.5 16.1
vertex 15.5 5.6 21.6
vertex 15.1 6.8 20.2
endloop
endfacet
facet normal 0.37 0.88 -0.29
outer loop
vertex 15.4 3.7 16.7
vertex 13.6 4.4 16.5
vertex 13.7 5.9 21.1
endloop
endfacet
facet normal 0.25 0.9 -0.35
outer loop
vertex 15.4 3.7 16.7
vertex 13.7 5.9 21.1
vertex 15.5 5.6 21.6
endloop
endfacet
facet normal 0.61 -0.75 0.24
outer loop
vertex 13.6 4.4 16.5
vertex 15.1 5.5 16.1
vertex 15.1 6.8 20.2
endloop
endfacet
facet normal 0.63 -0.75 0.23
outer loop
vertex 13.6 4.4 16.5
vertex 15.1 6.8 20.2
vertex 13.7 5.9 21.1
endloop
endfacet
facet normal -0.98 -0.12 0.18
outer loop
vertex 15.1 6.8 20.2
vertex 15.5 5.6 21.6
vertex 15.2 13.6 25.3
endloop
endfacet
facet normal -0.95 -0.18 0.26
outer loop
vertex 15.1 6.8 20.2
vertex 15.2 13.6 25.3
vertex 14.7 13.5 23.4
endloop
endfacet
facet normal 0.31 0.43 -0.85
outer loop
vertex 15.5 5.6 21.6
vertex 13.7 5.9 21.1
vertex 13.3 13.4 24.8
endloop
endfacet
facet normal 0.19 0.42 -0.89
outer loop
vertex 15.5 5.6 21.6
vertex 13.3 13.4 24.8
vertex 15.2 13.6 25.3
endloop
endfacet
facet normal 0.64 -0.3 0.7
outer loop
vertex 13.7 5.9 21.1
vertex 15.1 6.8 20.2
vertex 14.7 13.5 23.4
endloop
endfacet
facet normal 0.69 -0.29 0.67
outer loop
vertex 13.7 5.9 21.1
vertex 14.7 13.5 23.4
vertex 13.3 13.4 24.8
endloop
endfacet
facet normal -0.96 -0.08 0.26
outer loop
vertex 14.7 13.5 23.4
vertex 15.2 13.6 25.3
vertex 12.1 40 21.8
endloop
endfacet
facet normal -0.96 -0.08 0.25
outer loop
vertex 14.7 13.5 23.4
vertex 12.1 40 21.8
vertex 11.6 40 19.9
endloop
endfacet
facet normal 0.26 -0.1 -0.96
outer loop
vertex 15.2 13.6 25.3
vertex 13.3 13.4 24.8
vertex 10.2 40 21.3
endloop
endfacet
facet normal 0.25 -0.1 -0.96
outer loop
vertex 15.2 13.6 25.3
vertex 10.2 40 21.3
vertex 12.1 40 21.8
endloop
endfacet
facet normal 0.69 0.17 0.7
outer loop
vertex 13.3 13.4 24.8
vertex 14.7 13.5 23.4
vertex 11.6 40 19.9
endloop
endfacet
facet normal 0.7 0.17 0.7
outer loop
vertex 13.3 13.4 24.8
vertex 11.6 40 19.9
vertex 10.2 40 21.3
endloop
endfacet
facet normal -0.96 0.11 0.25
outer loop
vertex 11.6 40 19.9
vertex 12.1 40 21.8
vertex 16.7 71.9 25.3
endloop
endfacet
facet normal -0.96 0.11 0.26
outer loop
vertex 11.6 40 19.9
vertex 16.7 71.9 25.3
vertex 16.2 72 23.4
endloop
endfacet
facet normal 0.25 0.07 -0.96
outer loop
vertex 12.1 40 21.8
vertex 10.2 40 21.3
vertex 14.8 72.1 24.8
endloop
endfacet
facet normal 0.26 0.07 -0.96
outer loop
vertex 12.1 40 21.8
vertex 14.8 72.1 24.8
vertex 16.7 71.9 25.3
endloop
endfacet
facet normal 0.7 -0.18 0.7
outer loop
vertex 10.2 40 21.3
vertex 11.6 40 19.9
vertex 16.2 72 23.4
endloop
endfacet
facet normal 0.69 -0.18 0.7
outer loop
vertex 10.2 40 21.3
vertex 16.2 72 23.4
vertex 14.8 72.1 24.8
endloop
endfacet
facet normal -0.93 0.26 0.26
outer loop
vertex 16.2 72 23.4
vertex 16.7 71.9 25.3
vertex 17.3 78 21.4
endloop
endfacet
facet normal -0.9 0.28 0.35
outer loop
vertex 16.2 72 23.4
vertex 17.3 78 21.4
vertex 16.5 76.8 20.3
endloop
endfacet
facet normal 0.17 -0.52 -0.84
outer loop
vertex 16.7 71.9 25.3
vertex 14.8 72.1 24.8
vertex 15.4 78 21.3
endloop
endfacet
facet normal 0.04 -0.54 -0.84
outer loop
vertex 16.7 71.9 25.3
vertex 15.4 78 21.3
vertex 17.3 78 21.4
endloop
endfacet
facet normal 0.67 0.37 0.64
outer loop
vertex 14.8 72.1 24.8
vertex 16.2 72 23.4
vertex 16.5 76.8 20.3
endloop
endfacet
facet normal 0.79 0.25 0.56
outer loop
vertex 14.8 72.1 24.8
vertex 16.5 76.8 20.3
vertex 15.4 78 21.3
endloop
endfacet
facet normal -0.88 0.45 0.15
outer loop
vertex 16.5 76.8 20.3
vertex 17.3 78 21.4
vertex 17.3 79.6 16.6
endloop
endfacet
facet normal -0.91 0.4 0.1
outer loop
vertex 16.5 76.8 20.3
vertex 17.3 79.6 16.6
vertex 16.5 77.9 16.1
endloop
endfacet
facet normal 0.02 -0.95 -0.3
outer loop
vertex 17.3 78 21.4
vertex 15.4 78 21.3
vertex 15.4 79.5 16.5
endloop
endfacet
facet normal 0.07 -0.95 -0.32
outer loop
vertex 17.3 78 21.4
vertex 15.4 79.5 16.5
vertex 17.3 79.6 16.6
endloop
endfacet
facet normal 0.79 0.59 0.16
outer loop
vertex 15.4 78 21.3
vertex 16.5 76.8 20.3
vertex 16.5 77.9 16.1
endloop
endfacet
facet normal 0.83 0.53 0.17
outer loop
vertex 15.4 78 21.3
vertex 16.5 77.9 16.1
vertex 15.4 79.5 16.5
endloop
endfacet
facet normal 0.02 0.32 0.95
outer loop
vertex 13.6 4.4 16.5
vertex 15.4 3.7 16.7
vertex 15.1 5.5 16.1
endloop
endfacet
facet normal -0.04 -0.27 0.96
outer loop
vertex 16.5 77.9 16.1
vertex 17.3 79.6 16.6
vertex 15.4 79.5 16.5
endloop
endfacet
facet normal -0.99 -0.15 0.06
outer loop
vertex 5 5.5 16.1
vertex 5.3 3.7 16.7
vertex 5.3 5.6 21.6
endloop
endfacet
facet normal -0.97 -0.25 0.06
outer loop
vertex 5 5.5 16.1
vertex 5.3 5.6 21.6
vertex 4.9 6.8 20.2
endloop
endfacet
facet normal 0.37 0.88 -0.3
outer loop
vertex 5.3 3.7 16.7
vertex 3.5 4.4 16.5
vertex 3.5 6 21.2
endloop
endfacet
facet normal 0.28 0.9 -0.35
outer loop
vertex 5.3 3.7 16.7
vertex 3.5 6 21.2
vertex 5.3 5.6 21.6
endloop
endfacet
facet normal 0.62 -0.75 0.25
outer loop
vertex 3.5 4.4 16.5
vertex 5 5.5 16.1
vertex 4.9 6.8 20.2
endloop
endfacet
facet normal 0.61 -0.75 0.26
outer loop
vertex 3.5 4.4 16.5
vertex 4.9 6.8 20.2
vertex 3.5 6 21.2
endloop
endfacet
facet normal -0.98 -0.09 0.2
outer loop
vertex 4.9 6.8 20.2
vertex 5.3 5.6 21.6
vertex 5.3 13.5 25.3
endloop
endfacet
facet normal -0.96 -0.13 0.25
outer loop
vertex 4.9 6.8 20.2
vertex 5.3 13.5 25.3
vertex 4.8 13.5 23.4
endloop
endfacet
facet normal 0.28 0.41 -0.86
outer loop
vertex 5.3 5.6 21.6
vertex 3.5 6 21.2
vertex 3.5 13.5 24.8
endloop
endfacet
facet normal 0.24 0.41 -0.88
outer loop
vertex 5.3 5.6 21.6
vertex 3.5 13.5 24.8
vertex 5.3 13.5 25.3
endloop
endfacet
facet normal 0.66 -0.31 0.68
outer loop
vertex 3.5 6 21.2
vertex 4.9 6.8 20.2
vertex 4.8 13.5 23.4
endloop
endfacet
facet normal 0.7 -0.31 0.65
outer loop
vertex 3.5 6 21.2
vertex 4.8 13.5 23.4
vertex 3.5 13.5 24.8
endloop
endfacet
facet normal -0.97 0.02 0.25
outer loop
vertex 4.8 13.5 23.4
vertex 5.3 13.5 25.3
vertex 4.8 40 21.8
endloop
endfacet
facet normal -0.95 0.02 0.3
outer loop
vertex 4.8 13.5 23.4
vertex 4.8 40 21.8
vertex 4.2 40 19.9
endloop
endfacet
facet normal 0.27 -0.12 -0.96
outer loop
vertex 5.3 13.5 25.3
vertex 3.5 13.5 24.8
vertex 2.9 40 21.3
endloop
endfacet
facet normal 0.25 -0.12 -0.96
outer loop
vertex 5.3 13.5 25.3
vertex 2.9 40 21.3
vertex 4.8 40 21.8
endloop
endfacet
facet normal 0.73 0.11 0.68
outer loop
vertex 3.5 13.5 24.8
vertex 4.8 13.5 23.4
vertex 4.2 40 19.9
endloop
endfacet
facet normal 0.73 0.11 0.68
outer loop
vertex 3.5 13.5 24.8
vertex 4.2 40 19.9
vertex 2.9 40 21.3
endloop
endfacet
facet normal -0.95 0.03 0.3
outer loop
vertex 4.2 40 19.9
vertex 4.8 40 21.8
vertex 6.8 72 25.3
endloop
endfacet
facet normal -0.97 0.04 0.25
outer loop
vertex 4.2 40 19.9
vertex 6.8 72 25.3
vertex 6.3 72 23.4
endloop
endfacet
facet normal 0.25 0.09 -0.96
outer loop
vertex 4.8 40 21.8
vertex 2.9 40 21.3
vertex 5 72.1 24.8
endloop
endfacet
facet normal 0.27 0.09 -0.96
outer loop
vertex 4.8 40 21.8
vertex 5 72.1 24.8
vertex 6.8 72 25.3
endloop
endfacet
facet normal 0.73 -0.12 0.68
outer loop
vertex 2.9 40 21.3
vertex 4.2 40 19.9
vertex 6.3 72 23.4
endloop
endfacet
facet normal 0.72 -0.12 0.68
outer loop
vertex 2.9 40 21.3
vertex 6.3 72 23.4
vertex 5 72.1 24.8
endloop
endfacet
facet normal -0.95 0.21 0.25
outer loop
vertex 6.3 72 23.4
vertex 6.8 72 25.3
vertex 7.1 78.1 21.4
endloop
endfacet
facet normal -0.92 0.23 0.32
outer loop
vertex 6.3 72 23.4
vertex 7.1 78.1 21.4
vertex 6.4 76.8 20.3
endloop
endfacet
facet normal 0.2 -0.51 -0.84
outer loop
vertex 6.8 72 25.3
vertex 5 72.1 24.8
vertex 5.2 77.9 21.3
endloop
endfacet
facet normal 0.1 -0.54 -0.84
outer loop
vertex 6.8 72 25.3
vertex 5.2 77.9 21.3
vertex 7.1 78.1 21.4
endloop
endfacet
facet normal 0.69 0.38 0.61
outer loop
vertex 5 72.1 24.8
vertex 6.3 72 23.4
vertex 6.4 76.8 20.3
endloop
endfacet
facet normal 0.76 0.32 0.57
outer loop
vertex 5 72.1 24.8
vertex 6.4 76.8 20.3
vertex 5.2 77.9 21.3
endloop
endfacet
facet normal -0.91 0.39 0.12
outer loop
vertex 6.4 76.8 20.3
vertex 7.1 78.1 21.4
vertex 7.1 79.6 16.6
endloop
endfacet
facet normal -0.9 0.41 0.14
outer loop
vertex 6.4 76.8 20.3
vertex 7.1 79.6 16.6
vertex 6.3 78 16.1
endloop
endfacet
facet normal 0.12 -0.95 -0.3
outer loop
vertex 7.1 78.1 21.4
vertex 5.2 77.9 21.3
vertex 5.2 79.4 16.5
endloop
endfacet
facet normal 0.12 -0.95 -0.3
outer loop
vertex 7.1 78.1 21.4
vertex 5.2 79.4 16.5
vertex 7.1 79.6 16.6
endloop
endfacet
facet normal 0.74 0.65 0.17
outer loop
vertex 5.2 77.9 21.3
vertex 6.4 76.8 20.3
vertex 6.3 78 16.1
endloop
endfacet
facet normal 0.8 0.58 0.18
outer loop
vertex 5.2 77.9 21.3
vertex 6.3 78 16.1
vertex 5.2 79.4 16.5
endloop
endfacet
facet normal 0.02 0.32 0.95
outer loop
vertex 3.5 4.4 16.5
vertex 5.3 3.7 16.7
vertex 5 5.5 16.1
endloop
endfacet
facet normal -0.02 -0.29 0.96
outer loop
vertex 6.3 78 16.1
vertex 7.1 79.6 16.6
vertex 5.2 79.4 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -2.5 3.3 2.5
vertex -2.5 3.3 16.5
vertex -2.5 5.8 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -2.5 3.3 2.5
vertex -2.5 5.8 16.5
vertex -2.5 5.8 2.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -2.5 5.8 2.5
vertex -2.5 5.8 16.5
vertex 6.5 5.8 16.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -2.5 5.8 2.5
vertex 6.5 5.8 16.5
vertex 6.5 5.8 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 6.5 5.8 2.5
vertex 6.5 5.8 16.5
vertex 6.5 3.3 16.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 6.5 5.8 2.5
vertex 6.5 3.3 16.5
vertex 6.5 3.3 2.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 6.5 3.3 2.5
vertex 6.5 3.3 16.5
vertex -2.5 3.3 16.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 6.5 3.3 2.5
vertex -2.5 3.3 16.5
vertex -2.5 3.3 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -2.5 5.8 2.5
vertex 6.5 5.8 2.5
vertex 6.5 3.3 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -2.5 5.8 2.5
vertex 6.5 3.3 2.5
vertex -2.5 3.3 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.5 5.8 16.5
vertex -2.5 5.8 16.5
vertex -2.5 3.3 16.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.5 5.8 16.5
vertex -2.5 3.3 16.5
vertex 6.5 3.3 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -0.8 77.8 2.5
vertex -0.8 77.8 16.5
vertex -0.8 80.2 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -0.8 77.8 2.5
vertex -0.8 80.2 16.5
vertex -0.8 80.2 2.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -0.8 80.2 2.5
vertex -0.8 80.2 16.5
vertex 8.2 80.2 16.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -0.8 80.2 2.5
vertex 8.2 80.2 16.5
vertex 8.2 80.2 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 8.2 80.2 2.5
vertex 8.2 80.2 16.5
vertex 8.2 77.8 16.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 8.2 80.2 2.5
vertex 8.2 77.8 16.5
vertex 8.2 77.8 2.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8.2 77.8 2.5
vertex 8.2 77.8 16.5
vertex -0.8 77.8 16.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8.2 77.8 2.5
vertex -0.8 77.8 16.5
vertex -0.8 77.8 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -0.8 80.2 2.5
vertex 8.2 80.2 2.5
vertex 8.2 77.8 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -0.8 80.2 2.5
vertex 8.2 77.8 2.5
vertex -0.8 77.8 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8.2 80.2 16.5
vertex -0.8 80.2 16.5
vertex -0.8 77.8 16.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8.2 80.2 16.5
vertex -0.8 77.8 16.5
vertex 8.2 77.8 16.5
endloop
endfacet
facet normal -0.99 -0.15 0.06
outer loop
vertex -0.1 5.5 16.1
vertex 0.2 3.7 16.7
vertex 0.2 5.6 21.6
endloop
endfacet
facet normal -0.97 -0.25 0.06
outer loop
vertex -0.1 5.5 16.1
vertex 0.2 5.6 21.6
vertex -0.2 6.8 20.2
endloop
endfacet
facet normal 0.37 0.88 -0.3
outer loop
vertex 0.2 3.7 16.7
vertex -1.6 4.4 16.5
vertex -1.6 6 21.2
endloop
endfacet
facet normal 0.28 0.9 -0.35
outer loop
vertex 0.2 3.7 16.7
vertex -1.6 6 21.2
vertex 0.2 5.6 21.6
endloop
endfacet
facet normal 0.62 -0.75 0.25
outer loop
vertex -1.6 4.4 16.5
vertex -0.1 5.5 16.1
vertex -0.2 6.8 20.2
endloop
endfacet
facet normal 0.61 -0.75 0.26
outer loop
vertex -1.6 4.4 16.5
vertex -0.2 6.8 20.2
vertex -1.6 6 21.2
endloop
endfacet
facet normal -0.97 -0.08 0.21
outer loop
vertex -0.2 6.8 20.2
vertex 0.2 5.6 21.6
vertex 0.4 13.5 25.3
endloop
endfacet
facet normal -0.94 -0.14 0.3
outer loop
vertex -0.2 6.8 20.2
vertex 0.4 13.5 25.3
vertex -0.2 13.5 23.4
endloop
endfacet
facet normal 0.28 0.41 -0.87
outer loop
vertex 0.2 5.6 21.6
vertex -1.6 6 21.2
vertex -1.5 13.5 24.8
endloop
endfacet
facet normal 0.23 0.41 -0.88
outer loop
vertex 0.2 5.6 21.6
vertex -1.5 13.5 24.8
vertex 0.4 13.5 25.3
endloop
endfacet
facet normal 0.67 -0.32 0.67
outer loop
vertex -1.6 6 21.2
vertex -0.2 6.8 20.2
vertex -0.2 13.5 23.4
endloop
endfacet
facet normal 0.69 -0.32 0.64
outer loop
vertex -1.6 6 21.2
vertex -0.2 13.5 23.4
vertex -1.5 13.5 24.8
endloop
endfacet
facet normal -0.95 0.06 0.3
outer loop
vertex -0.2 13.5 23.4
vertex 0.4 13.5 25.3
vertex 1.1 40 21.8
endloop
endfacet
facet normal -0.97 0.06 0.25
outer loop
vertex -0.2 13.5 23.4
vertex 1.1 40 21.8
vertex 0.6 40 19.9
endloop
endfacet
facet normal 0.25 -0.13 -0.96
outer loop
vertex 0.4 13.5 25.3
vertex -1.5 13.5 24.8
vertex -0.7 40 21.3
endloop
endfacet
facet normal 0.27 -0.13 -0.95
outer loop
vertex 0.4 13.5 25.3
vertex -0.7 40 21.3
vertex 1.1 40 21.8
endloop
endfacet
facet normal 0.73 0.07 0.68
outer loop
vertex -1.5 13.5 24.8
vertex -0.2 13.5 23.4
vertex 0.6 40 19.9
endloop
endfacet
facet normal 0.73 0.07 0.68
outer loop
vertex -1.5 13.5 24.8
vertex 0.6 40 19.9
vertex -0.7 40 21.3
endloop
endfacet
facet normal -0.97 0 0.25
outer loop
vertex 0.6 40 19.9
vertex 1.1 40 21.8
vertex 1.9 72 25.3
endloop
endfacet
facet normal -0.95 -0.01 0.3
outer loop
vertex 0.6 40 19.9
vertex 1.9 72 25.3
vertex 1.3 72 23.4
endloop
endfacet
facet normal 0.27 0.1 -0.96
outer loop
vertex 1.1 40 21.8
vertex -0.7 40 21.3
vertex 0 72 24.8
endloop
endfacet
facet normal 0.25 0.1 -0.96
outer loop
vertex 1.1 40 21.8
vertex 0 72 24.8
vertex 1.9 72 25.3
endloop
endfacet
facet normal 0.73 -0.09 0.68
outer loop
vertex -0.7 40 21.3
vertex 0.6 40 19.9
vertex 1.3 72 23.4
endloop
endfacet
facet normal 0.73 -0.09 0.68
outer loop
vertex -0.7 40 21.3
vertex 1.3 72 23.4
vertex 0 72 24.8
endloop
endfacet
facet normal -0.93 0.2 0.29
outer loop
vertex 1.3 72 23.4
vertex 1.9 72 25.3
vertex 2 78.1 21.4
endloop
endfacet
facet normal -0.92 0.21 0.33
outer loop
vertex 1.3 72 23.4
vertex 2 78.1 21.4
vertex 1.3 76.8 20.3
endloop
endfacet
facet normal 0.22 -0.5 -0.84
outer loop
vertex 1.9 72 25.3
vertex 0 72 24.8
vertex 0.1 77.9 21.3
endloop
endfacet
facet normal 0.1 -0.54 -0.84
outer loop
vertex 1.9 72 25.3
vertex 0.1 77.9 21.3
vertex 2 78.1 21.4
endloop
endfacet
facet normal 0.67 0.4 0.62
outer loop
vertex 0 72 24.8
vertex 1.3 72 23.4
vertex 1.3 76.8 20.3
endloop
endfacet
facet normal 0.76 0.32 0.56
outer loop
vertex 0 72 24.8
vertex 1.3 76.8 20.3
vertex 0.1 77.9 21.3
endloop
endfacet
facet normal -0.91 0.39 0.12
outer loop
vertex 1.3 76.8 20.3
vertex 2 78.1 21.4
vertex 2 79.6 16.6
endloop
endfacet
facet normal -0.92 0.37 0.11
outer loop
vertex 1.3 76.8 20.3
vertex 2 79.6 16.6
vertex 1.3 78 16.1
endloop
endfacet
facet normal 0.12 -0.95 -0.3
outer loop
vertex 2 78.1 21.4
vertex 0.1 77.9 21.3
vertex 0.1 79.4 16.5
endloop
endfacet
facet normal 0.12 -0.95 -0.3
outer loop
vertex 2 78.1 21.4
vertex 0.1 79.4 16.5
vertex 2 79.6 16.6
endloop
endfacet
facet normal 0.74 0.64 0.18
outer loop
vertex 0.1 77.9 21.3
vertex 1.3 76.8 20.3
vertex 1.3 78 16.1
endloop
endfacet
facet normal 0.77 0.61 0.19
outer loop
vertex 0.1 77.9 21.3
vertex 1.3 78 16.1
vertex 0.1 79.4 16.5
endloop
endfacet
facet normal 0.02 0.32 0.95
outer loop
vertex -1.6 4.4 16.5
vertex 0.2 3.7 16.7
vertex -0.1 5.5 16.1
endloop
endfacet
facet normal -0.02 -0.29 0.96
outer loop
vertex 1.3 78 16.1
vertex 2 79.6 16.6
vertex 0.1 79.4 16.5
endloop
endfacet
facet normal -0.99 -0.15 0.06
outer loop
vertex -5.2 5.5 16.1
vertex -4.9 3.7 16.7
vertex -4.9 5.6 21.6
endloop
endfacet
facet normal -0.98 -0.18 0.06
outer loop
vertex -5.2 5.5 16.1
vertex -4.9 5.6 21.6
vertex -5.2 6.8 20.2
endloop
endfacet
facet normal 0.37 0.88 -0.3
outer loop
vertex -4.9 3.7 16.7
vertex -6.7 4.4 16.5
vertex -6.7 6 21.2
endloop
endfacet
facet normal 0.28 0.9 -0.35
outer loop
vertex -4.9 3.7 16.7
vertex -6.7 6 21.2
vertex -4.9 5.6 21.6
endloop
endfacet
facet normal 0.61 -0.75 0.24
outer loop
vertex -6.7 4.4 16.5
vertex -5.2 5.5 16.1
vertex -5.2 6.8 20.2
endloop
endfacet
facet normal 0.58 -0.77 0.26
outer loop
vertex -6.7 4.4 16.5
vertex -5.2 6.8 20.2
vertex -6.7 6 21.2
endloop
endfacet
facet normal -0.98 -0.04 0.17
outer loop
vertex -5.2 6.8 20.2
vertex -4.9 5.6 21.6
vertex -4.6 13.5 25.2
endloop
endfacet
facet normal -0.96 -0.11 0.27
outer loop
vertex -5.2 6.8 20.2
vertex -4.6 13.5 25.2
vertex -5.1 13.5 23.4
endloop
endfacet
facet normal 0.28 0.4 -0.87
outer loop
vertex -4.9 5.6 21.6
vertex -6.7 6 21.2
vertex -6.4 13.6 24.8
endloop
endfacet
facet normal 0.22 0.4 -0.89
outer loop
vertex -4.9 5.6 21.6
vertex -6.4 13.6 24.8
vertex -4.6 13.5 25.2
endloop
endfacet
facet normal 0.64 -0.34 0.69
outer loop
vertex -6.7 6 21.2
vertex -5.2 6.8 20.2
vertex -5.1 13.5 23.4
endloop
endfacet
facet normal 0.68 -0.34 0.65
outer loop
vertex -6.7 6 21.2
vertex -5.1 13.5 23.4
vertex -6.4 13.6 24.8
endloop
endfacet
facet normal -0.96 0.11 0.27
outer loop
vertex -5.1 13.5 23.4
vertex -4.6 13.5 25.2
vertex -2.5 40 21.7
endloop
endfacet
facet normal -0.94 0.11 0.31
outer loop
vertex -5.1 13.5 23.4
vertex -2.5 40 21.7
vertex -3.1 40 19.9
endloop
endfacet
facet normal 0.21 -0.14 -0.97
outer loop
vertex -4.6 13.5 25.2
vertex -6.4 13.6 24.8
vertex -4.4 40 21.3
endloop
endfacet
facet normal 0.2 -0.14 -0.97
outer loop
vertex -4.6 13.5 25.2
vertex -4.4 40 21.3
vertex -2.5 40 21.7
endloop
endfacet
facet normal 0.73 0.03 0.68
outer loop
vertex -6.4 13.6 24.8
vertex -5.1 13.5 23.4
vertex -3.1 40 19.9
endloop
endfacet
facet normal 0.73 0.03 0.68
outer loop
vertex -6.4 13.6 24.8
vertex -3.1 40 19.9
vertex -4.4 40 21.3
endloop
endfacet
facet normal -0.95 -0.05 0.32
outer loop
vertex -3.1 40 19.9
vertex -2.5 40 21.7
vertex -3.1 72 25.2
endloop
endfacet
facet normal -0.96 -0.04 0.27
outer loop
vertex -3.1 40 19.9
vertex -3.1 72 25.2
vertex -3.6 72 23.4
endloop
endfacet
facet normal 0.2 0.11 -0.97
outer loop
vertex -2.5 40 21.7
vertex -4.4 40 21.3
vertex -4.9 72 24.8
endloop
endfacet
facet normal 0.22 0.11 -0.97
outer loop
vertex -2.5 40 21.7
vertex -4.9 72 24.8
vertex -3.1 72 25.2
endloop
endfacet
facet normal 0.73 -0.06 0.68
outer loop
vertex -4.4 40 21.3
vertex -3.1 40 19.9
vertex -3.6 72 23.4
endloop
endfacet
facet normal 0.73 -0.06 0.68
outer loop
vertex -4.4 40 21.3
vertex -3.6 72 23.4
vertex -4.9 72 24.8
endloop
endfacet
facet normal -0.95 0.16 0.26
outer loop
vertex -3.6 72 23.4
vertex -3.1 72 25.2
vertex -3.1 78.1 21.5
endloop
endfacet
facet normal -0.94 0.17 0.29
outer loop
vertex -3.6 72 23.4
vertex -3.1 78.1 21.5
vertex -3.7 76.8 20.3
endloop
endfacet
facet normal 0.19 -0.5 -0.84
outer loop
vertex -3.1 72 25.2
vertex -4.9 72 24.8
vertex -4.9 77.9 21.3
endloop
endfacet
facet normal 0.15 -0.51 -0.85
outer loop
vertex -3.1 72 25.2
vertex -4.9 77.9 21.3
vertex -3.1 78.1 21.5
endloop
endfacet
facet normal 0.67 0.41 0.62
outer loop
vertex -4.9 72 24.8
vertex -3.6 72 23.4
vertex -3.7 76.8 20.3
endloop
endfacet
facet normal 0.76 0.33 0.55
outer loop
vertex -4.9 72 24.8
vertex -3.7 76.8 20.3
vertex -4.9 77.9 21.3
endloop
endfacet
facet normal -0.94 0.33 0.11
outer loop
vertex -3.7 76.8 20.3
vertex -3.1 78.1 21.5
vertex -3.1 79.7 16.6
endloop
endfacet
facet normal -0.93 0.35 0.12
outer loop
vertex -3.7 76.8 20.3
vertex -3.1 79.7 16.6
vertex -3.8 78 16.1
endloop
endfacet
facet normal 0.14 -0.95 -0.3
outer loop
vertex -3.1 78.1 21.5
vertex -4.9 77.9 21.3
vertex -4.9 79.4 16.5
endloop
endfacet
facet normal 0.17 -0.94 -0.31
outer loop
vertex -3.1 78.1 21.5
vertex -4.9 79.4 16.5
vertex -3.1 79.7 16.6
endloop
endfacet
facet normal 0.74 0.65 0.17
outer loop
vertex -4.9 77.9 21.3
vertex -3.7 76.8 20.3
vertex -3.8 78 16.1
endloop
endfacet
facet normal 0.8 0.58 0.18
outer loop
vertex -4.9 77.9 21.3
vertex -3.8 78 16.1
vertex -4.9 79.4 16.5
endloop
endfacet
facet normal 0.02 0.32 0.95
outer loop
vertex -6.7 4.4 16.5
vertex -4.9 3.7 16.7
vertex -5.2 5.5 16.1
endloop
endfacet
facet normal -0.01 -0.28 0.96
outer loop
vertex -3.8 78 16.1
vertex -3.1 79.7 16.6
vertex -4.9 79.4 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -15.2 3.3 2.5
vertex -15.2 3.3 16.5
vertex -15.2 5.8 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -15.2 3.3 2.5
vertex -15.2 5.8 16.5
vertex -15.2 5.8 2.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -15.2 5.8 2.5
vertex -15.2 5.8 16.5
vertex -6.2 5.8 16.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -15.2 5.8 2.5
vertex -6.2 5.8 16.5
vertex -6.2 5.8 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -6.2 5.8 2.5
vertex -6.2 5.8 16.5
vertex -6.2 3.3 16.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -6.2 5.8 2.5
vertex -6.2 3.3 16.5
vertex -6.2 3.3 2.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -6.2 3.3 2.5
vertex -6.2 3.3 16.5
vertex -15.2 3.3 16.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -6.2 3.3 2.5
vertex -15.2 3.3 16.5
vertex -15.2 3.3 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15.2 5.8 2.5
vertex -6.2 5.8 2.5
vertex -6.2 3.3 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15.2 5.8 2.5
vertex -6.2 3.3 2.5
vertex -15.2 3.3 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -6.2 5.8 16.5
vertex -15.2 5.8 16.5
vertex -15.2 3.3 16.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -6.2 5.8 16.5
vertex -15.2 3.3 16.5
vertex -6.2 3.3 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -13.5 77.8 2.5
vertex -13.5 77.8 16.5
vertex -13.5 80.2 16.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -13.5 77.8 2.5
vertex -13.5 80.2 16.5
vertex -13.5 80.2 2.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -13.5 80.2 2.5
vertex -13.5 80.2 16.5
vertex -4.5 80.2 16.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -13.5 80.2 2.5
vertex -4.5 80.2 16.5
vertex -4.5 80.2 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -4.5 80.2 2.5
vertex -4.5 80.2 16.5
vertex -4.5 77.8 16.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -4.5 80.2 2.5
vertex -4.5 77.8 16.5
vertex -4.5 77.8 2.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -4.5 77.8 2.5
vertex -4.5 77.8 16.5
vertex -13.5 77.8 16.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -4.5 77.8 2.5
vertex -13.5 77.8 16.5
vertex -13.5 77.8 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -13.5 80.2 2.5
vertex -4.5 80.2 2.5
vertex -4.5 77.8 2.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -13.5 80.2 2.5
vertex -4.5 77.8 2.5
vertex -13.5 77.8 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -4.5 80.2 16.5
vertex -13.5 80.2 16.5
vertex -13.5 77.8 16.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -4.5 80.2 16.5
vertex -13.5 77.8 16.5
vertex -4.5 77.8 16.5
endloop
endfacet
facet normal -0.99 -0.14 0.07
outer loop
vertex -10.3 5.5 16.1
vertex -10 3.7 16.7
vertex -9.9 5.6 21.6
endloop
endfacet
facet normal -0.97 -0.24 0.07
outer loop
vertex -10.3 5.5 16.1
vertex -9.9 5.6 21.6
vertex -10.3 6.8 20.2
endloop
endfacet
facet normal 0.37 0.88 -0.31
outer loop
vertex -10 3.7 16.7
vertex -11.8 4.4 16.5
vertex -11.7 6 21.2
endloop
endfacet
facet normal 0.28 0.89 -0.35
outer loop
vertex -10 3.7 16.7
vertex -11.7 6 21.2
vertex -9.9 5.6 21.6
endloop
endfacet
facet normal 0.61 -0.75 0.24
outer loop
vertex -11.8 4.4 16.5
vertex -10.3 5.5 16.1
vertex -10.3 6.8 20.2
endloop
endfacet
facet normal 0.61 -0.76 0.24
outer loop
vertex -11.8 4.4 16.5
vertex -10.3 6.8 20.2
vertex -11.7 6 21.2
endloop
endfacet
facet normal -0.97 -0.06 0.23
outer loop
vertex -10.3 6.8 20.2
vertex -9.9 5.6 21.6
vertex -9.5 13.4 25.2
endloop
endfacet
facet normal -0.94 -0.12 0.31
outer loop
vertex -10.3 6.8 20.2
vertex -9.5 13.4 25.2
vertex -10.1 13.5 23.4
endloop
endfacet
facet normal 0.28 0.4 -0.87
outer loop
vertex -9.9 5.6 21.6
vertex -11.7 6 21.2
vertex -11.3 13.6 24.8
endloop
endfacet
facet normal 0.24 0.4 -0.89
outer loop
vertex -9.9 5.6 21.6
vertex -11.3 13.6 24.8
vertex -9.5 13.4 25.2
endloop
endfacet
facet normal 0.67 -0.34 0.66
outer loop
vertex -11.7 6 21.2
vertex -10.3 6.8 20.2
vertex -10.1 13.5 23.4
endloop
endfacet
facet normal 0.7 -0.33 0.63
outer loop
vertex -11.7 6 21.2
vertex -10.1 13.5 23.4
vertex -11.3 13.6 24.8
endloop
endfacet
facet normal -0.93 0.16 0.32
outer loop
vertex -10.1 13.5 23.4
vertex -9.5 13.4 25.2
vertex -6.2 40 21.7
endloop
endfacet
facet normal -0.94 0.16 0.31
outer loop
vertex -10.1 13.5 23.4
vertex -6.2 40 21.7
vertex -6.8 40 19.9
endloop
endfacet
facet normal 0.2 -0.15 -0.97
outer loop
vertex -9.5 13.4 25.2
vertex -11.3 13.6 24.8
vertex -8.1 40 21.3
endloop
endfacet
facet normal 0.2 -0.15 -0.97
outer loop
vertex -9.5 13.4 25.2
vertex -8.1 40 21.3
vertex -6.2 40 21.7
endloop
endfacet
facet normal 0.76 -0.01 0.65
outer loop
vertex -11.3 13.6 24.8
vertex -10.1 13.5 23.4
vertex -6.8 40 19.9
endloop
endfacet
facet normal 0.73 0 0.68
outer loop
vertex -11.3 13.6 24.8
vertex -6.8 40 19.9
vertex -8.1 40 21.3
endloop
endfacet
facet normal -0.95 -0.09 0.32
outer loop
vertex -6.8 40 19.9
vertex -6.2 40 21.7
vertex -8 72 25.2
endloop
endfacet
facet normal -0.95 -0.09 0.32
outer loop
vertex -6.8 40 19.9
vertex -8 72 25.2
vertex -8.6 72 23.4
endloop
endfacet
facet normal 0.2 0.12 -0.97
outer loop
vertex -6.2 40 21.7
vertex -8.1 40 21.3
vertex -9.8 71.9 24.8
endloop
endfacet
facet normal 0.21 0.12 -0.97
outer loop
vertex -6.2 40 21.7
vertex -9.8 71.9 24.8
vertex -8 72 25.2
endloop
endfacet
facet normal 0.73 -0.03 0.68
outer loop
vertex -8.1 40 21.3
vertex -6.8 40 19.9
vertex -8.6 72 23.4
endloop
endfacet
facet normal 0.76 -0.03 0.65
outer loop
vertex -8.1 40 21.3
vertex -8.6 72 23.4
vertex -9.8 71.9 24.8
endloop
endfacet
facet normal -0.94 0.16 0.31
outer loop
vertex -8.6 72 23.4
vertex -8 72 25.2
vertex -8.2 78.2 21.5
endloop
endfacet
facet normal -0.94 0.15 0.3
outer loop
vertex -8.6 72 23.4
vertex -8.2 78.2 21.5
vertex -8.8 76.8 20.3
endloop
endfacet
facet normal 0.22 -0.49 -0.85
outer loop
vertex -8 72 25.2
vertex -9.8 71.9 24.8
vertex -10 77.9 21.3
endloop
endfacet
facet normal 0.18 -0.5 -0.85
outer loop
vertex -8 72 25.2
vertex -10 77.9 21.3
vertex -8.2 78.2 21.5
endloop
endfacet
facet normal 0.67 0.42 0.61
outer loop
vertex -9.8 71.9 24.8
vertex -8.6 72 23.4
vertex -8.8 76.8 20.3
endloop
endfacet
facet normal 0.77 0.34 0.54
outer loop
vertex -9.8 71.9 24.8
vertex -8.8 76.8 20.3
vertex -10 77.9 21.3
endloop
endfacet
facet normal -0.94 0.32 0.1
outer loop
vertex -8.8 76.8 20.3
vertex -8.2 78.2 21.5
vertex -8.2 79.7 16.6
endloop
endfacet
facet normal -0.95 0.31 0.09
outer loop
vertex -8.8 76.8 20.3
vertex -8.2 79.7 16.6
vertex -8.8 78 16.1
endloop
endfacet
facet normal 0.19 -0.94 -0.29
outer loop
vertex -8.2 78.2 21.5
vertex -10 77.9 21.3
vertex -10 79.4 16.5
endloop
endfacet
facet normal 0.17 -0.94 -0.29
outer loop
vertex -8.2 78.2 21.5
vertex -10 79.4 16.5
vertex -8.2 79.7 16.6
endloop
endfacet
facet normal 0.74 0.64 0.18
outer loop
vertex -10 77.9 21.3
vertex -8.8 76.8 20.3
vertex -8.8 78 16.1
endloop
endfacet
facet normal 0.77 0.61 0.19
outer loop
vertex -10 77.9 21.3
vertex -8.8 78 16.1
vertex -10 79.4 16.5
endloop
endfacet
facet normal 0.02 0.32 0.95
outer loop
vertex -11.8 4.4 16.5
vertex -10 3.7 16.7
vertex -10.3 5.5 16.1
endloop
endfacet
facet normal -0.01 -0.28 0.96
outer loop
vertex -8.8 78 16.1
vertex -8.2 79.7 16.6
vertex -10 79.4 16.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.7 -2.7 13.6
vertex -2.3 -7.6 13.6
vertex 2.7 -12.6 13.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.7 -2.7 13.6
vertex 2.7 -12.6 13.6
vertex 7.6 -7.6 13.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 12.6 -11.4 12.6
vertex 12.6 -11.4 16.4
vertex 12.6 -3.8 16.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 12.6 -11.4 12.6
vertex 12.6 -3.8 16.4
vertex 12.6 -3.8 12.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 12.6 -3.8 12.6
vertex 12.6 -3.8 16.4
vertex 21.8 -3.8 16.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 12.6 -3.8 12.6
vertex 21.8 -3.8 16.4
vertex 21.8 -3.8 12.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 21.8 -3.8 12.6
vertex 21.8 -3.8 16.4
vertex 21.8 -11.4 16.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 21.8 -3.8 12.6
vertex 21.8 -11.4 16.4
vertex 21.8 -11.4 12.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 21.8 -11.4 12.6
vertex 21.8 -11.4 16.4
vertex 12.6 -11.4 16.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 21.8 -11.4 12.6
vertex 12.6 -11.4 16.4
vertex 12.6 -11.4 12.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 21.8 -3.8 16.4
vertex 12.6 -3.8 16.4
vertex 12.6 -11.4 16.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 21.8 -3.8 16.4
vertex 12.6 -11.4 16.4
vertex 21.8 -11.4 16.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 51.8 -49.4 5
vertex 51.8 -52.2 10
vertex 51.8 -58.7 10
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 51.8 -49.4 5
vertex 51.8 -58.7 10
vertex 51.8 -61.4 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 51.8 -49.4 5
vertex 51.8 -61.4 5
vertex 51.8 -58.7 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 51.8 -52.2 0
vertex 51.8 -49.4 5
vertex 51.8 -58.7 0
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex 37 -52.2 0
vertex 37 -49.4 5
vertex 51.8 -49.4 5
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex 37 -52.2 0
vertex 51.8 -49.4 5
vertex 51.8 -52.2 0
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex 37 -49.4 5
vertex 37 -52.2 10
vertex 51.8 -52.2 10
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex 37 -49.4 5
vertex 51.8 -52.2 10
vertex 51.8 -49.4 5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37 -52.2 10
vertex 37 -58.7 10
vertex 51.8 -58.7 10
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37 -52.2 10
vertex 51.8 -58.7 10
vertex 51.8 -52.2 10
endloop
endfacet
facet normal 0 -0.88 0.48
outer loop
vertex 37 -58.7 10
vertex 37 -61.4 5
vertex 51.8 -61.4 5
endloop
endfacet
facet normal 0 -0.88 0.48
outer loop
vertex 37 -58.7 10
vertex 51.8 -61.4 5
vertex 51.8 -58.7 10
endloop
endfacet
facet normal 0 -0.88 -0.48
outer loop
vertex 37 -61.4 5
vertex 37 -58.7 0
vertex 51.8 -58.7 0
endloop
endfacet
facet normal 0 -0.88 -0.48
outer loop
vertex 37 -61.4 5
vertex 51.8 -58.7 0
vertex 51.8 -61.4 5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 37 -58.7 0
vertex 37 -52.2 0
vertex 51.8 -52.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 37 -58.7 0
vertex 51.8 -52.2 0
vertex 51.8 -58.7 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 56.2 -61.4 0
vertex 56.2 -61.4 10
vertex 56.2 -49.4 10
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 56.2 -61.4 0
vertex 56.2 -49.4 10
vertex 56.2 -49.4 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 56.2 -49.4 0
vertex 56.2 -49.4 10
vertex 57 -49.4 10
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 56.2 -49.4 0
vertex 57 -49.4 10
vertex 57 -49.4 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 57 -49.4 0
vertex 57 -49.4 10
vertex 57 -61.4 10
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 57 -49.4 0
vertex 57 -61.4 10
vertex 57 -61.4 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 57 -61.4 0
vertex 57 -61.4 10
vertex 56.2 -61.4 10
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 57 -61.4 0
vertex 56.2 -61.4 10
vertex 56.2 -61.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.2 -49.4 0
vertex 57 -49.4 0
vertex 57 -61.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.2 -49.4 0
vertex 57 -61.4 0
vertex 56.2 -61.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 57 -49.4 10
vertex 56.2 -49.4 10
vertex 56.2 -61.4 10
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 57 -49.4 10
vertex 56.2 -61.4 10
vertex 57 -61.4 10
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 60.2 -61.4 0
vertex 60.2 -61.4 10
vertex 60.2 -49.4 10
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 60.2 -61.4 0
vertex 60.2 -49.4 10
vertex 60.2 -49.4 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 60.2 -49.4 0
vertex 60.2 -49.4 10
vertex 61 -49.4 10
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 60.2 -49.4 0
vertex 61 -49.4 10
vertex 61 -49.4 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 61 -49.4 0
vertex 61 -49.4 10
vertex 61 -61.4 10
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 61 -49.4 0
vertex 61 -61.4 10
vertex 61 -61.4 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 61 -61.4 0
vertex 61 -61.4 10
vertex 60.2 -61.4 10
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 61 -61.4 0
vertex 60.2 -61.4 10
vertex 60.2 -61.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 60.2 -49.4 0
vertex 61 -49.4 0
vertex 61 -61.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 60.2 -49.4 0
vertex 61 -61.4 0
vertex 60.2 -61.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 61 -49.4 10
vertex 60.2 -49.4 10
vertex 60.2 -61.4 10
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 61 -49.4 10
vertex 60.2 -61.4 10
vertex 61 -61.4 10
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 60.2 -53.2 7.3
vertex 60.2 -55.4 8.2
vertex 60.2 -57.7 7.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57 -57.7 7.3
vertex 57 -55.4 8.2
vertex 57 -53.2 7.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 60.2 -52.2 5
vertex 60.2 -53.2 7.3
vertex 60.2 -57.7 7.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57 -57.7 7.3
vertex 57 -53.2 7.3
vertex 57 -52.2 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 60.2 -52.2 5
vertex 60.2 -57.7 7.3
vertex 60.2 -58.6 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57 -58.6 5
vertex 57 -57.7 7.3
vertex 57 -52.2 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 60.2 -52.2 5
vertex 60.2 -58.6 5
vertex 60.2 -57.7 2.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57 -57.7 2.7
vertex 57 -58.6 5
vertex 57 -52.2 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 60.2 -53.2 2.7
vertex 60.2 -52.2 5
vertex 60.2 -57.7 2.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57 -57.7 2.7
vertex 57 -52.2 5
vertex 57 -53.2 2.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 60.2 -55.4 1.8
vertex 60.2 -53.2 2.7
vertex 60.2 -57.7 2.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57 -57.7 2.7
vertex 57 -53.2 2.7
vertex 57 -55.4 1.8
endloop
endfacet
facet normal 0 0.92 0.4
outer loop
vertex 57 -52.2 5
vertex 57 -53.2 7.3
vertex 60.2 -53.2 7.3
endloop
endfacet
facet normal 0 0.92 0.4
outer loop
vertex 57 -52.2 5
vertex 60.2 -53.2 7.3
vertex 60.2 -52.2 5
endloop
endfacet
facet normal 0 0.38 0.93
outer loop
vertex 57 -53.2 7.3
vertex 57 -55.4 8.2
vertex 60.2 -55.4 8.2
endloop
endfacet
facet normal 0 0.38 0.93
outer loop
vertex 57 -53.2 7.3
vertex 60.2 -55.4 8.2
vertex 60.2 -53.2 7.3
endloop
endfacet
facet normal 0 -0.36 0.93
outer loop
vertex 57 -55.4 8.2
vertex 57 -57.7 7.3
vertex 60.2 -57.7 7.3
endloop
endfacet
facet normal 0 -0.36 0.93
outer loop
vertex 57 -55.4 8.2
vertex 60.2 -57.7 7.3
vertex 60.2 -55.4 8.2
endloop
endfacet
facet normal 0 -0.93 0.36
outer loop
vertex 57 -57.7 7.3
vertex 57 -58.6 5
vertex 60.2 -58.6 5
endloop
endfacet
facet normal 0 -0.93 0.36
outer loop
vertex 57 -57.7 7.3
vertex 60.2 -58.6 5
vertex 60.2 -57.7 7.3
endloop
endfacet
facet normal 0 -0.93 -0.36
outer loop
vertex 57 -58.6 5
vertex 57 -57.7 2.7
vertex 60.2 -57.7 2.7
endloop
endfacet
facet normal 0 -0.93 -0.36
outer loop
vertex 57 -58.6 5
vertex 60.2 -57.7 2.7
vertex 60.2 -58.6 5
endloop
endfacet
facet normal 0 -0.36 -0.93
outer loop
vertex 57 -57.7 2.7
vertex 57 -55.4 1.8
vertex 60.2 -55.4 1.8
endloop
endfacet
facet normal 0 -0.36 -0.93
outer loop
vertex 57 -57.7 2.7
vertex 60.2 -55.4 1.8
vertex 60.2 -57.7 2.7
endloop
endfacet
facet normal 0 0.38 -0.93
outer loop
vertex 57 -55.4 1.8
vertex 57 -53.2 2.7
vertex 60.2 -53.2 2.7
endloop
endfacet
facet normal 0 0.38 -0.93
outer loop
vertex 57 -55.4 1.8
vertex 60.2 -53.2 2.7
vertex 60.2 -55.4 1.8
endloop
endfacet
facet normal 0 0.92 -0.4
outer loop
vertex 57 -53.2 2.7
vertex 57 -52.2 5
vertex 60.2 -52.2 5
endloop
endfacet
facet normal 0 0.92 -0.4
outer loop
vertex 57 -53.2 2.7
vertex 60.2 -52.2 5
vertex 60.2 -53.2 2.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 58.6 -56.2 8.3
vertex 58.6 -58 9.1
vertex 58.6 -59.9 8.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57.2 -59.9 8.3
vertex 57.2 -58 9.1
vertex 57.2 -56.2 8.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 58.6 -55.4 6.5
vertex 58.6 -56.2 8.3
vertex 58.6 -59.9 8.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57.2 -59.9 8.3
vertex 57.2 -56.2 8.3
vertex 57.2 -55.4 6.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 58.6 -55.4 6.5
vertex 58.6 -59.9 8.3
vertex 58.6 -60.6 6.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57.2 -60.6 6.5
vertex 57.2 -59.9 8.3
vertex 57.2 -55.4 6.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 58.6 -55.4 6.5
vertex 58.6 -60.6 6.5
vertex 58.6 -59.9 4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57.2 -59.9 4.7
vertex 57.2 -60.6 6.5
vertex 57.2 -55.4 6.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 58.6 -56.2 4.7
vertex 58.6 -55.4 6.5
vertex 58.6 -59.9 4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57.2 -59.9 4.7
vertex 57.2 -55.4 6.5
vertex 57.2 -56.2 4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 58.6 -58 3.9
vertex 58.6 -56.2 4.7
vertex 58.6 -59.9 4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57.2 -59.9 4.7
vertex 57.2 -56.2 4.7
vertex 57.2 -58 3.9
endloop
endfacet
facet normal 0 0.91 0.41
outer loop
vertex 57.2 -55.4 6.5
vertex 57.2 -56.2 8.3
vertex 58.6 -56.2 8.3
endloop
endfacet
facet normal 0 0.91 0.41
outer loop
vertex 57.2 -55.4 6.5
vertex 58.6 -56.2 8.3
vertex 58.6 -55.4 6.5
endloop
endfacet
facet normal 0 0.41 0.91
outer loop
vertex 57.2 -56.2 8.3
vertex 57.2 -58 9.1
vertex 58.6 -58 9.1
endloop
endfacet
facet normal 0 0.41 0.91
outer loop
vertex 57.2 -56.2 8.3
vertex 58.6 -58 9.1
vertex 58.6 -56.2 8.3
endloop
endfacet
facet normal 0 -0.39 0.92
outer loop
vertex 57.2 -58 9.1
vertex 57.2 -59.9 8.3
vertex 58.6 -59.9 8.3
endloop
endfacet
facet normal 0 -0.39 0.92
outer loop
vertex 57.2 -58 9.1
vertex 58.6 -59.9 8.3
vertex 58.6 -58 9.1
endloop
endfacet
facet normal 0 -0.93 0.36
outer loop
vertex 57.2 -59.9 8.3
vertex 57.2 -60.6 6.5
vertex 58.6 -60.6 6.5
endloop
endfacet
facet normal 0 -0.93 0.36
outer loop
vertex 57.2 -59.9 8.3
vertex 58.6 -60.6 6.5
vertex 58.6 -59.9 8.3
endloop
endfacet
facet normal 0 -0.93 -0.36
outer loop
vertex 57.2 -60.6 6.5
vertex 57.2 -59.9 4.7
vertex 58.6 -59.9 4.7
endloop
endfacet
facet normal 0 -0.93 -0.36
outer loop
vertex 57.2 -60.6 6.5
vertex 58.6 -59.9 4.7
vertex 58.6 -60.6 6.5
endloop
endfacet
facet normal 0 -0.39 -0.92
outer loop
vertex 57.2 -59.9 4.7
vertex 57.2 -58 3.9
vertex 58.6 -58 3.9
endloop
endfacet
facet normal 0 -0.39 -0.92
outer loop
vertex 57.2 -59.9 4.7
vertex 58.6 -58 3.9
vertex 58.6 -59.9 4.7
endloop
endfacet
facet normal 0 0.41 -0.91
outer loop
vertex 57.2 -58 3.9
vertex 57.2 -56.2 4.7
vertex 58.6 -56.2 4.7
endloop
endfacet
facet normal 0 0.41 -0.91
outer loop
vertex 57.2 -58 3.9
vertex 58.6 -56.2 4.7
vertex 58.6 -58 3.9
endloop
endfacet
facet normal 0 0.91 -0.41
outer loop
vertex 57.2 -56.2 4.7
vertex 57.2 -55.4 6.5
vertex 58.6 -55.4 6.5
endloop
endfacet
facet normal 0 0.91 -0.41
outer loop
vertex 57.2 -56.2 4.7
vertex 58.6 -55.4 6.5
vertex 58.6 -56.2 4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 72 -54.4 6.1
vertex 72 -55.4 6.5
vertex 72 -56.5 6.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 60 -56.5 6.1
vertex 60 -55.4 6.5
vertex 60 -54.4 6.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 72 -53.9 5
vertex 72 -54.4 6.1
vertex 72 -56.5 6.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 60 -56.5 6.1
vertex 60 -54.4 6.1
vertex 60 -53.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 72 -53.9 5
vertex 72 -56.5 6.1
vertex 72 -56.9 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 60 -56.9 5
vertex 60 -56.5 6.1
vertex 60 -53.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 72 -53.9 5
vertex 72 -56.9 5
vertex 72 -56.5 3.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 60 -56.5 3.9
vertex 60 -56.9 5
vertex 60 -53.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 72 -54.4 3.9
vertex 72 -53.9 5
vertex 72 -56.5 3.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 60 -56.5 3.9
vertex 60 -53.9 5
vertex 60 -54.4 3.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 72 -55.4 3.5
vertex 72 -54.4 3.9
vertex 72 -56.5 3.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 60 -56.5 3.9
vertex 60 -54.4 3.9
vertex 60 -55.4 3.5
endloop
endfacet
facet normal 0 0.91 0.41
outer loop
vertex 60 -53.9 5
vertex 60 -54.4 6.1
vertex 72 -54.4 6.1
endloop
endfacet
facet normal 0 0.91 0.41
outer loop
vertex 60 -53.9 5
vertex 72 -54.4 6.1
vertex 72 -53.9 5
endloop
endfacet
facet normal 0 0.37 0.93
outer loop
vertex 60 -54.4 6.1
vertex 60 -55.4 6.5
vertex 72 -55.4 6.5
endloop
endfacet
facet normal 0 0.37 0.93
outer loop
vertex 60 -54.4 6.1
vertex 72 -55.4 6.5
vertex 72 -54.4 6.1
endloop
endfacet
facet normal 0 -0.34 0.94
outer loop
vertex 60 -55.4 6.5
vertex 60 -56.5 6.1
vertex 72 -56.5 6.1
endloop
endfacet
facet normal 0 -0.34 0.94
outer loop
vertex 60 -55.4 6.5
vertex 72 -56.5 6.1
vertex 72 -55.4 6.5
endloop
endfacet
facet normal 0 -0.94 0.34
outer loop
vertex 60 -56.5 6.1
vertex 60 -56.9 5
vertex 72 -56.9 5
endloop
endfacet
facet normal 0 -0.94 0.34
outer loop
vertex 60 -56.5 6.1
vertex 72 -56.9 5
vertex 72 -56.5 6.1
endloop
endfacet
facet normal 0 -0.94 -0.34
outer loop
vertex 60 -56.9 5
vertex 60 -56.5 3.9
vertex 72 -56.5 3.9
endloop
endfacet
facet normal 0 -0.94 -0.34
outer loop
vertex 60 -56.9 5
vertex 72 -56.5 3.9
vertex 72 -56.9 5
endloop
endfacet
facet normal 0 -0.34 -0.94
outer loop
vertex 60 -56.5 3.9
vertex 60 -55.4 3.5
vertex 72 -55.4 3.5
endloop
endfacet
facet normal 0 -0.34 -0.94
outer loop
vertex 60 -56.5 3.9
vertex 72 -55.4 3.5
vertex 72 -56.5 3.9
endloop
endfacet
facet normal 0 0.37 -0.93
outer loop
vertex 60 -55.4 3.5
vertex 60 -54.4 3.9
vertex 72 -54.4 3.9
endloop
endfacet
facet normal 0 0.37 -0.93
outer loop
vertex 60 -55.4 3.5
vertex 72 -54.4 3.9
vertex 72 -55.4 3.5
endloop
endfacet
facet normal 0 0.91 -0.41
outer loop
vertex 60 -54.4 3.9
vertex 60 -53.9 5
vertex 72 -53.9 5
endloop
endfacet
facet normal 0 0.91 -0.41
outer loop
vertex 60 -54.4 3.9
vertex 72 -53.9 5
vertex 72 -54.4 3.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 44 -62.4 0
vertex 44 -62.4 11.3
vertex 44 -48.4 11.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 44 -62.4 0
vertex 44 -48.4 11.3
vertex 44 -48.4 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 44 -48.4 0
vertex 44 -48.4 11.3
vertex 56.4 -48.4 11.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 44 -48.4 0
vertex 56.4 -48.4 11.3
vertex 56.4 -48.4 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 56.4 -48.4 0
vertex 56.4 -48.4 11.3
vertex 56.4 -62.4 11.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 56.4 -48.4 0
vertex 56.4 -62.4 11.3
vertex 56.4 -62.4 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 56.4 -62.4 0
vertex 56.4 -62.4 11.3
vertex 44 -62.4 11.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 56.4 -62.4 0
vertex 44 -62.4 11.3
vertex 44 -62.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44 -48.4 0
vertex 56.4 -48.4 0
vertex 56.4 -62.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44 -48.4 0
vertex 56.4 -62.4 0
vertex 44 -62.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.4 -48.4 11.3
vertex 44 -48.4 11.3
vertex 44 -62.4 11.3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.4 -48.4 11.3
vertex 44 -62.4 11.3
vertex 56.4 -62.4 11.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 43.9 -67.1 0
vertex 43.9 -67.1 2.5
vertex 43.9 -43.7 2.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 43.9 -67.1 0
vertex 43.9 -43.7 2.5
vertex 43.9 -43.7 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 49.3 -43.7 0
vertex 49.3 -43.7 2.5
vertex 49.3 -67.1 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 49.3 -43.7 0
vertex 49.3 -67.1 2.5
vertex 49.3 -67.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.3 -43.7 2.5
vertex 43.9 -43.7 2.5
vertex 43.9 -67.1 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.3 -43.7 2.5
vertex 43.9 -67.1 2.5
vertex 49.3 -67.1 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.8 -46.5 4.1
vertex 47.7 -44.5 4.1
vertex 45.3 -44.5 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.3 -44.5 2.5
vertex 47.7 -44.5 2.5
vertex 48.8 -46.5 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.8 -46.5 4.1
vertex 45.3 -44.5 4.1
vertex 44.2 -46.5 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.2 -46.5 2.5
vertex 45.3 -44.5 2.5
vertex 48.8 -46.5 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.7 -48.5 4.1
vertex 48.8 -46.5 4.1
vertex 44.2 -46.5 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.2 -46.5 2.5
vertex 48.8 -46.5 2.5
vertex 47.7 -48.5 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.7 -48.5 4.1
vertex 44.2 -46.5 4.1
vertex 45.3 -48.5 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.3 -48.5 2.5
vertex 44.2 -46.5 2.5
vertex 47.7 -48.5 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.8 -64.4 4.1
vertex 47.7 -62.4 4.1
vertex 45.3 -62.4 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.3 -62.4 2.5
vertex 47.7 -62.4 2.5
vertex 48.8 -64.4 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.8 -64.4 4.1
vertex 45.3 -62.4 4.1
vertex 44.2 -64.4 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.2 -64.4 2.5
vertex 45.3 -62.4 2.5
vertex 48.8 -64.4 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.7 -66.4 4.1
vertex 48.8 -64.4 4.1
vertex 44.2 -64.4 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.2 -64.4 2.5
vertex 48.8 -64.4 2.5
vertex 47.7 -66.4 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.7 -66.4 4.1
vertex 44.2 -64.4 4.1
vertex 45.3 -66.4 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.3 -66.4 2.5
vertex 44.2 -64.4 2.5
vertex 47.7 -66.4 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -52.2 12.9
vertex 63.8 -55.4 13.5
vertex 63.8 -58.7 12.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -58.7 12.9
vertex 61.8 -55.4 13.5
vertex 61.8 -52.2 12.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -49.4 11
vertex 63.8 -52.2 12.9
vertex 63.8 -58.7 12.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -58.7 12.9
vertex 61.8 -52.2 12.9
vertex 61.8 -49.4 11
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -49.4 11
vertex 63.8 -58.7 12.9
vertex 63.8 -61.4 11
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -61.4 11
vertex 61.8 -58.7 12.9
vertex 61.8 -49.4 11
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -47.6 8.3
vertex 63.8 -49.4 11
vertex 63.8 -61.4 11
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -61.4 11
vertex 61.8 -49.4 11
vertex 61.8 -47.6 8.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -47.6 8.3
vertex 63.8 -61.4 11
vertex 63.8 -63.3 8.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -63.3 8.3
vertex 61.8 -61.4 11
vertex 61.8 -47.6 8.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -46.9 5
vertex 63.8 -47.6 8.3
vertex 63.8 -63.3 8.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -63.3 8.3
vertex 61.8 -47.6 8.3
vertex 61.8 -46.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -46.9 5
vertex 63.8 -63.3 8.3
vertex 63.8 -63.9 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -63.9 5
vertex 61.8 -63.3 8.3
vertex 61.8 -46.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -46.9 5
vertex 63.8 -63.9 5
vertex 63.8 -63.3 1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -63.3 1.7
vertex 61.8 -63.9 5
vertex 61.8 -46.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -47.6 1.7
vertex 63.8 -46.9 5
vertex 63.8 -63.3 1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -63.3 1.7
vertex 61.8 -46.9 5
vertex 61.8 -47.6 1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -49.4 -1
vertex 63.8 -47.6 1.7
vertex 63.8 -63.3 1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -63.3 1.7
vertex 61.8 -47.6 1.7
vertex 61.8 -49.4 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -49.4 -1
vertex 63.8 -63.3 1.7
vertex 63.8 -61.4 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -61.4 -1
vertex 61.8 -63.3 1.7
vertex 61.8 -49.4 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -52.2 -2.9
vertex 63.8 -49.4 -1
vertex 63.8 -61.4 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -61.4 -1
vertex 61.8 -49.4 -1
vertex 61.8 -52.2 -2.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -52.2 -2.9
vertex 63.8 -61.4 -1
vertex 63.8 -58.7 -2.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -58.7 -2.9
vertex 61.8 -61.4 -1
vertex 61.8 -52.2 -2.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63.8 -55.4 -3.5
vertex 63.8 -52.2 -2.9
vertex 63.8 -58.7 -2.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 61.8 -58.7 -2.9
vertex 61.8 -52.2 -2.9
vertex 61.8 -55.4 -3.5
endloop
endfacet
facet normal 0 0.98 0.21
outer loop
vertex 61.8 -46.9 5
vertex 61.8 -47.6 8.3
vertex 63.8 -47.6 8.3
endloop
endfacet
facet normal 0 0.98 0.21
outer loop
vertex 61.8 -46.9 5
vertex 63.8 -47.6 8.3
vertex 63.8 -46.9 5
endloop
endfacet
facet normal 0 0.83 0.55
outer loop
vertex 61.8 -47.6 8.3
vertex 61.8 -49.4 11
vertex 63.8 -49.4 11
endloop
endfacet
facet normal 0 0.83 0.55
outer loop
vertex 61.8 -47.6 8.3
vertex 63.8 -49.4 11
vertex 63.8 -47.6 8.3
endloop
endfacet
facet normal 0 0.56 0.83
outer loop
vertex 61.8 -49.4 11
vertex 61.8 -52.2 12.9
vertex 63.8 -52.2 12.9
endloop
endfacet
facet normal 0 0.56 0.83
outer loop
vertex 61.8 -49.4 11
vertex 63.8 -52.2 12.9
vertex 63.8 -49.4 11
endloop
endfacet
facet normal 0 0.18 0.98
outer loop
vertex 61.8 -52.2 12.9
vertex 61.8 -55.4 13.5
vertex 63.8 -55.4 13.5
endloop
endfacet
facet normal 0 0.18 0.98
outer loop
vertex 61.8 -52.2 12.9
vertex 63.8 -55.4 13.5
vertex 63.8 -52.2 12.9
endloop
endfacet
facet normal 0 -0.18 0.98
outer loop
vertex 61.8 -55.4 13.5
vertex 61.8 -58.7 12.9
vertex 63.8 -58.7 12.9
endloop
endfacet
facet normal 0 -0.18 0.98
outer loop
vertex 61.8 -55.4 13.5
vertex 63.8 -58.7 12.9
vertex 63.8 -55.4 13.5
endloop
endfacet
facet normal 0 -0.58 0.82
outer loop
vertex 61.8 -58.7 12.9
vertex 61.8 -61.4 11
vertex 63.8 -61.4 11
endloop
endfacet
facet normal 0 -0.58 0.82
outer loop
vertex 61.8 -58.7 12.9
vertex 63.8 -61.4 11
vertex 63.8 -58.7 12.9
endloop
endfacet
facet normal 0 -0.82 0.58
outer loop
vertex 61.8 -61.4 11
vertex 61.8 -63.3 8.3
vertex 63.8 -63.3 8.3
endloop
endfacet
facet normal 0 -0.82 0.58
outer loop
vertex 61.8 -61.4 11
vertex 63.8 -63.3 8.3
vertex 63.8 -61.4 11
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex 61.8 -63.3 8.3
vertex 61.8 -63.9 5
vertex 63.8 -63.9 5
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex 61.8 -63.3 8.3
vertex 63.8 -63.9 5
vertex 63.8 -63.3 8.3
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex 61.8 -63.9 5
vertex 61.8 -63.3 1.7
vertex 63.8 -63.3 1.7
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex 61.8 -63.9 5
vertex 63.8 -63.3 1.7
vertex 63.8 -63.9 5
endloop
endfacet
facet normal 0 -0.82 -0.58
outer loop
vertex 61.8 -63.3 1.7
vertex 61.8 -61.4 -1
vertex 63.8 -61.4 -1
endloop
endfacet
facet normal 0 -0.82 -0.58
outer loop
vertex 61.8 -63.3 1.7
vertex 63.8 -61.4 -1
vertex 63.8 -63.3 1.7
endloop
endfacet
facet normal 0 -0.58 -0.82
outer loop
vertex 61.8 -61.4 -1
vertex 61.8 -58.7 -2.9
vertex 63.8 -58.7 -2.9
endloop
endfacet
facet normal 0 -0.58 -0.82
outer loop
vertex 61.8 -61.4 -1
vertex 63.8 -58.7 -2.9
vertex 63.8 -61.4 -1
endloop
endfacet
facet normal 0 -0.18 -0.98
outer loop
vertex 61.8 -58.7 -2.9
vertex 61.8 -55.4 -3.5
vertex 63.8 -55.4 -3.5
endloop
endfacet
facet normal 0 -0.18 -0.98
outer loop
vertex 61.8 -58.7 -2.9
vertex 63.8 -55.4 -3.5
vertex 63.8 -58.7 -2.9
endloop
endfacet
facet normal 0 0.18 -0.98
outer loop
vertex 61.8 -55.4 -3.5
vertex 61.8 -52.2 -2.9
vertex 63.8 -52.2 -2.9
endloop
endfacet
facet normal 0 0.18 -0.98
outer loop
vertex 61.8 -55.4 -3.5
vertex 63.8 -52.2 -2.9
vertex 63.8 -55.4 -3.5
endloop
endfacet
facet normal 0 0.56 -0.83
outer loop
vertex 61.8 -52.2 -2.9
vertex 61.8 -49.4 -1
vertex 63.8 -49.4 -1
endloop
endfacet
facet normal 0 0.56 -0.83
outer loop
vertex 61.8 -52.2 -2.9
vertex 63.8 -49.4 -1
vertex 63.8 -52.2 -2.9
endloop
endfacet
facet normal 0 0.83 -0.55
outer loop
vertex 61.8 -49.4 -1
vertex 61.8 -47.6 1.7
vertex 63.8 -47.6 1.7
endloop
endfacet
facet normal 0 0.83 -0.55
outer loop
vertex 61.8 -49.4 -1
vertex 63.8 -47.6 1.7
vertex 63.8 -49.4 -1
endloop
endfacet
facet normal 0 0.98 -0.21
outer loop
vertex 61.8 -47.6 1.7
vertex 61.8 -46.9 5
vertex 63.8 -46.9 5
endloop
endfacet
facet normal 0 0.98 -0.21
outer loop
vertex 61.8 -47.6 1.7
vertex 63.8 -46.9 5
vertex 63.8 -47.6 1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -52.4 12.4
vertex 101.8 -55.4 13
vertex 101.8 -58.5 12.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -58.5 12.4
vertex 63.8 -55.4 13
vertex 63.8 -52.4 12.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -49.8 10.7
vertex 101.8 -52.4 12.4
vertex 101.8 -58.5 12.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -58.5 12.4
vertex 63.8 -52.4 12.4
vertex 63.8 -49.8 10.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -49.8 10.7
vertex 101.8 -58.5 12.4
vertex 101.8 -55.4 11
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -55.4 11
vertex 63.8 -58.5 12.4
vertex 63.8 -49.8 10.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -55.4 11
vertex 101.8 -58.5 12.4
vertex 101.8 -61.1 10.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -61.1 10.7
vertex 63.8 -58.5 12.4
vertex 63.8 -55.4 11
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -49.8 10.7
vertex 101.8 -55.4 11
vertex 101.8 -53.1 10.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -53.1 10.5
vertex 63.8 -55.4 11
vertex 63.8 -49.8 10.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -57.7 10.5
vertex 101.8 -55.4 11
vertex 101.8 -61.1 10.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -61.1 10.7
vertex 63.8 -55.4 11
vertex 63.8 -57.7 10.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -48 8.1
vertex 101.8 -49.8 10.7
vertex 101.8 -53.1 10.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -53.1 10.5
vertex 63.8 -49.8 10.7
vertex 63.8 -48 8.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -57.7 10.5
vertex 101.8 -61.1 10.7
vertex 101.8 -62.8 8.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -62.8 8.1
vertex 63.8 -61.1 10.7
vertex 63.8 -57.7 10.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -48 8.1
vertex 101.8 -53.1 10.5
vertex 101.8 -51.2 9.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -51.2 9.2
vertex 63.8 -53.1 10.5
vertex 63.8 -48 8.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -59.7 9.2
vertex 101.8 -57.7 10.5
vertex 101.8 -62.8 8.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -62.8 8.1
vertex 63.8 -57.7 10.5
vertex 63.8 -59.7 9.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -48 8.1
vertex 101.8 -51.2 9.2
vertex 101.8 -49.9 7.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -49.9 7.3
vertex 63.8 -51.2 9.2
vertex 63.8 -48 8.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -61 7.3
vertex 101.8 -59.7 9.2
vertex 101.8 -62.8 8.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -62.8 8.1
vertex 63.8 -59.7 9.2
vertex 63.8 -61 7.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -47.4 5
vertex 101.8 -48 8.1
vertex 101.8 -49.9 7.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -49.9 7.3
vertex 63.8 -48 8.1
vertex 63.8 -47.4 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -61 7.3
vertex 101.8 -62.8 8.1
vertex 101.8 -63.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -63.4 5
vertex 63.8 -62.8 8.1
vertex 63.8 -61 7.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -47.4 5
vertex 101.8 -49.9 7.3
vertex 101.8 -49.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -49.4 5
vertex 63.8 -49.9 7.3
vertex 63.8 -47.4 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -61.4 5
vertex 101.8 -61 7.3
vertex 101.8 -63.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -63.4 5
vertex 63.8 -61 7.3
vertex 63.8 -61.4 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -61.4 5
vertex 101.8 -63.4 5
vertex 101.8 -62.8 1.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -62.8 1.9
vertex 63.8 -63.4 5
vertex 63.8 -61.4 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -61 2.7
vertex 101.8 -61.4 5
vertex 101.8 -62.8 1.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -62.8 1.9
vertex 63.8 -61.4 5
vertex 63.8 -61 2.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -48 1.9
vertex 101.8 -47.4 5
vertex 101.8 -49.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -49.4 5
vertex 63.8 -47.4 5
vertex 63.8 -48 1.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -48 1.9
vertex 101.8 -49.4 5
vertex 101.8 -49.9 2.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -49.9 2.7
vertex 63.8 -49.4 5
vertex 63.8 -48 1.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -48 1.9
vertex 101.8 -49.9 2.7
vertex 101.8 -51.2 0.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -51.2 0.8
vertex 63.8 -49.9 2.7
vertex 63.8 -48 1.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -59.7 0.8
vertex 101.8 -61 2.7
vertex 101.8 -62.8 1.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -62.8 1.9
vertex 63.8 -61 2.7
vertex 63.8 -59.7 0.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -49.8 -0.7
vertex 101.8 -48 1.9
vertex 101.8 -51.2 0.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -51.2 0.8
vertex 63.8 -48 1.9
vertex 63.8 -49.8 -0.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -59.7 0.8
vertex 101.8 -62.8 1.9
vertex 101.8 -61.1 -0.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -61.1 -0.7
vertex 63.8 -62.8 1.9
vertex 63.8 -59.7 0.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -49.8 -0.7
vertex 101.8 -51.2 0.8
vertex 101.8 -53.1 -0.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -53.1 -0.5
vertex 63.8 -51.2 0.8
vertex 63.8 -49.8 -0.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -57.7 -0.5
vertex 101.8 -59.7 0.8
vertex 101.8 -61.1 -0.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -61.1 -0.7
vertex 63.8 -59.7 0.8
vertex 63.8 -57.7 -0.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -49.8 -0.7
vertex 101.8 -53.1 -0.5
vertex 101.8 -55.4 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -55.4 -1
vertex 63.8 -53.1 -0.5
vertex 63.8 -49.8 -0.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -55.4 -1
vertex 101.8 -57.7 -0.5
vertex 101.8 -61.1 -0.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -61.1 -0.7
vertex 63.8 -57.7 -0.5
vertex 63.8 -55.4 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -52.4 -2.4
vertex 101.8 -49.8 -0.7
vertex 101.8 -55.4 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -55.4 -1
vertex 63.8 -49.8 -0.7
vertex 63.8 -52.4 -2.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -55.4 -1
vertex 101.8 -61.1 -0.7
vertex 101.8 -58.5 -2.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -58.5 -2.4
vertex 63.8 -61.1 -0.7
vertex 63.8 -55.4 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -52.4 -2.4
vertex 101.8 -55.4 -1
vertex 101.8 -58.5 -2.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -58.5 -2.4
vertex 63.8 -55.4 -1
vertex 63.8 -52.4 -2.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 101.8 -55.4 -3
vertex 101.8 -52.4 -2.4
vertex 101.8 -58.5 -2.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 63.8 -58.5 -2.4
vertex 63.8 -52.4 -2.4
vertex 63.8 -55.4 -3
endloop
endfacet
facet normal 0 0.98 0.19
outer loop
vertex 63.8 -47.4 5
vertex 63.8 -48 8.1
vertex 101.8 -48 8.1
endloop
endfacet
facet normal 0 0.98 0.19
outer loop
vertex 63.8 -47.4 5
vertex 101.8 -48 8.1
vertex 101.8 -47.4 5
endloop
endfacet
facet normal 0 0.82 0.57
outer loop
vertex 63.8 -48 8.1
vertex 63.8 -49.8 10.7
vertex 101.8 -49.8 10.7
endloop
endfacet
facet normal 0 0.82 0.57
outer loop
vertex 63.8 -48 8.1
vertex 101.8 -49.8 10.7
vertex 101.8 -48 8.1
endloop
endfacet
facet normal 0 0.55 0.84
outer loop
vertex 63.8 -49.8 10.7
vertex 63.8 -52.4 12.4
vertex 101.8 -52.4 12.4
endloop
endfacet
facet normal 0 0.55 0.84
outer loop
vertex 63.8 -49.8 10.7
vertex 101.8 -52.4 12.4
vertex 101.8 -49.8 10.7
endloop
endfacet
facet normal 0 0.2 0.98
outer loop
vertex 63.8 -52.4 12.4
vertex 63.8 -55.4 13
vertex 101.8 -55.4 13
endloop
endfacet
facet normal 0 0.2 0.98
outer loop
vertex 63.8 -52.4 12.4
vertex 101.8 -55.4 13
vertex 101.8 -52.4 12.4
endloop
endfacet
facet normal 0 -0.19 0.98
outer loop
vertex 63.8 -55.4 13
vertex 63.8 -58.5 12.4
vertex 101.8 -58.5 12.4
endloop
endfacet
facet normal 0 -0.19 0.98
outer loop
vertex 63.8 -55.4 13
vertex 101.8 -58.5 12.4
vertex 101.8 -55.4 13
endloop
endfacet
facet normal 0 -0.55 0.84
outer loop
vertex 63.8 -58.5 12.4
vertex 63.8 -61.1 10.7
vertex 101.8 -61.1 10.7
endloop
endfacet
facet normal 0 -0.55 0.84
outer loop
vertex 63.8 -58.5 12.4
vertex 101.8 -61.1 10.7
vertex 101.8 -58.5 12.4
endloop
endfacet
facet normal 0 -0.84 0.55
outer loop
vertex 63.8 -61.1 10.7
vertex 63.8 -62.8 8.1
vertex 101.8 -62.8 8.1
endloop
endfacet
facet normal 0 -0.84 0.55
outer loop
vertex 63.8 -61.1 10.7
vertex 101.8 -62.8 8.1
vertex 101.8 -61.1 10.7
endloop
endfacet
facet normal 0 -0.98 0.19
outer loop
vertex 63.8 -62.8 8.1
vertex 63.8 -63.4 5
vertex 101.8 -63.4 5
endloop
endfacet
facet normal 0 -0.98 0.19
outer loop
vertex 63.8 -62.8 8.1
vertex 101.8 -63.4 5
vertex 101.8 -62.8 8.1
endloop
endfacet
facet normal 0 -0.98 -0.19
outer loop
vertex 63.8 -63.4 5
vertex 63.8 -62.8 1.9
vertex 101.8 -62.8 1.9
endloop
endfacet
facet normal 0 -0.98 -0.19
outer loop
vertex 63.8 -63.4 5
vertex 101.8 -62.8 1.9
vertex 101.8 -63.4 5
endloop
endfacet
facet normal 0 -0.84 -0.55
outer loop
vertex 63.8 -62.8 1.9
vertex 63.8 -61.1 -0.7
vertex 101.8 -61.1 -0.7
endloop
endfacet
facet normal 0 -0.84 -0.55
outer loop
vertex 63.8 -62.8 1.9
vertex 101.8 -61.1 -0.7
vertex 101.8 -62.8 1.9
endloop
endfacet
facet normal 0 -0.55 -0.84
outer loop
vertex 63.8 -61.1 -0.7
vertex 63.8 -58.5 -2.4
vertex 101.8 -58.5 -2.4
endloop
endfacet
facet normal 0 -0.55 -0.84
outer loop
vertex 63.8 -61.1 -0.7
vertex 101.8 -58.5 -2.4
vertex 101.8 -61.1 -0.7
endloop
endfacet
facet normal 0 -0.19 -0.98
outer loop
vertex 63.8 -58.5 -2.4
vertex 63.8 -55.4 -3
vertex 101.8 -55.4 -3
endloop
endfacet
facet normal 0 -0.19 -0.98
outer loop
vertex 63.8 -58.5 -2.4
vertex 101.8 -55.4 -3
vertex 101.8 -58.5 -2.4
endloop
endfacet
facet normal 0 0.2 -0.98
outer loop
vertex 63.8 -55.4 -3
vertex 63.8 -52.4 -2.4
vertex 101.8 -52.4 -2.4
endloop
endfacet
facet normal 0 0.2 -0.98
outer loop
vertex 63.8 -55.4 -3
vertex 101.8 -52.4 -2.4
vertex 101.8 -55.4 -3
endloop
endfacet
facet normal 0 0.55 -0.84
outer loop
vertex 63.8 -52.4 -2.4
vertex 63.8 -49.8 -0.7
vertex 101.8 -49.8 -0.7
endloop
endfacet
facet normal 0 0.55 -0.84
outer loop
vertex 63.8 -52.4 -2.4
vertex 101.8 -49.8 -0.7
vertex 101.8 -52.4 -2.4
endloop
endfacet
facet normal 0 0.82 -0.57
outer loop
vertex 63.8 -49.8 -0.7
vertex 63.8 -48 1.9
vertex 101.8 -48 1.9
endloop
endfacet
facet normal 0 0.82 -0.57
outer loop
vertex 63.8 -49.8 -0.7
vertex 101.8 -48 1.9
vertex 101.8 -49.8 -0.7
endloop
endfacet
facet normal 0 0.98 -0.19
outer loop
vertex 63.8 -48 1.9
vertex 63.8 -47.4 5
vertex 101.8 -47.4 5
endloop
endfacet
facet normal 0 0.98 -0.19
outer loop
vertex 63.8 -48 1.9
vertex 101.8 -47.4 5
vertex 101.8 -48 1.9
endloop
endfacet
facet normal 0 -0.98 -0.21
outer loop
vertex 101.8 -49.4 5
vertex 101.8 -49.9 7.3
vertex 63.8 -49.9 7.3
endloop
endfacet
facet normal 0 -0.98 -0.21
outer loop
vertex 101.8 -49.4 5
vertex 63.8 -49.9 7.3
vertex 63.8 -49.4 5
endloop
endfacet
facet normal 0 -0.83 -0.56
outer loop
vertex 101.8 -49.9 7.3
vertex 101.8 -51.2 9.2
vertex 63.8 -51.2 9.2
endloop
endfacet
facet normal 0 -0.83 -0.56
outer loop
vertex 101.8 -49.9 7.3
vertex 63.8 -51.2 9.2
vertex 63.8 -49.9 7.3
endloop
endfacet
facet normal 0 -0.56 -0.83
outer loop
vertex 101.8 -51.2 9.2
vertex 101.8 -53.1 10.5
vertex 63.8 -53.1 10.5
endloop
endfacet
facet normal 0 -0.56 -0.83
outer loop
vertex 101.8 -51.2 9.2
vertex 63.8 -53.1 10.5
vertex 63.8 -51.2 9.2
endloop
endfacet
facet normal 0 -0.21 -0.98
outer loop
vertex 101.8 -53.1 10.5
vertex 101.8 -55.4 11
vertex 63.8 -55.4 11
endloop
endfacet
facet normal 0 -0.21 -0.98
outer loop
vertex 101.8 -53.1 10.5
vertex 63.8 -55.4 11
vertex 63.8 -53.1 10.5
endloop
endfacet
facet normal 0 0.21 -0.98
outer loop
vertex 101.8 -55.4 11
vertex 101.8 -57.7 10.5
vertex 63.8 -57.7 10.5
endloop
endfacet
facet normal 0 0.21 -0.98
outer loop
vertex 101.8 -55.4 11
vertex 63.8 -57.7 10.5
vertex 63.8 -55.4 11
endloop
endfacet
facet normal 0 0.54 -0.84
outer loop
vertex 101.8 -57.7 10.5
vertex 101.8 -59.7 9.2
vertex 63.8 -59.7 9.2
endloop
endfacet
facet normal 0 0.54 -0.84
outer loop
vertex 101.8 -57.7 10.5
vertex 63.8 -59.7 9.2
vertex 63.8 -57.7 10.5
endloop
endfacet
facet normal 0 0.83 -0.56
outer loop
vertex 101.8 -59.7 9.2
vertex 101.8 -61 7.3
vertex 63.8 -61 7.3
endloop
endfacet
facet normal 0 0.83 -0.56
outer loop
vertex 101.8 -59.7 9.2
vertex 63.8 -61 7.3
vertex 63.8 -59.7 9.2
endloop
endfacet
facet normal 0 0.99 -0.17
outer loop
vertex 101.8 -61 7.3
vertex 101.8 -61.4 5
vertex 63.8 -61.4 5
endloop
endfacet
facet normal 0 0.99 -0.17
outer loop
vertex 101.8 -61 7.3
vertex 63.8 -61.4 5
vertex 63.8 -61 7.3
endloop
endfacet
facet normal 0 0.99 0.17
outer loop
vertex 101.8 -61.4 5
vertex 101.8 -61 2.7
vertex 63.8 -61 2.7
endloop
endfacet
facet normal 0 0.99 0.17
outer loop
vertex 101.8 -61.4 5
vertex 63.8 -61 2.7
vertex 63.8 -61.4 5
endloop
endfacet
facet normal 0 0.83 0.56
outer loop
vertex 101.8 -61 2.7
vertex 101.8 -59.7 0.8
vertex 63.8 -59.7 0.8
endloop
endfacet
facet normal 0 0.83 0.56
outer loop
vertex 101.8 -61 2.7
vertex 63.8 -59.7 0.8
vertex 63.8 -61 2.7
endloop
endfacet
facet normal 0 0.54 0.84
outer loop
vertex 101.8 -59.7 0.8
vertex 101.8 -57.7 -0.5
vertex 63.8 -57.7 -0.5
endloop
endfacet
facet normal 0 0.54 0.84
outer loop
vertex 101.8 -59.7 0.8
vertex 63.8 -57.7 -0.5
vertex 63.8 -59.7 0.8
endloop
endfacet
facet normal 0 0.21 0.98
outer loop
vertex 101.8 -57.7 -0.5
vertex 101.8 -55.4 -1
vertex 63.8 -55.4 -1
endloop
endfacet
facet normal 0 0.21 0.98
outer loop
vertex 101.8 -57.7 -0.5
vertex 63.8 -55.4 -1
vertex 63.8 -57.7 -0.5
endloop
endfacet
facet normal 0 -0.21 0.98
outer loop
vertex 101.8 -55.4 -1
vertex 101.8 -53.1 -0.5
vertex 63.8 -53.1 -0.5
endloop
endfacet
facet normal 0 -0.21 0.98
outer loop
vertex 101.8 -55.4 -1
vertex 63.8 -53.1 -0.5
vertex 63.8 -55.4 -1
endloop
endfacet
facet normal 0 -0.56 0.83
outer loop
vertex 101.8 -53.1 -0.5
vertex 101.8 -51.2 0.8
vertex 63.8 -51.2 0.8
endloop
endfacet
facet normal 0 -0.56 0.83
outer loop
vertex 101.8 -53.1 -0.5
vertex 63.8 -51.2 0.8
vertex 63.8 -53.1 -0.5
endloop
endfacet
facet normal 0 -0.83 0.56
outer loop
vertex 101.8 -51.2 0.8
vertex 101.8 -49.9 2.7
vertex 63.8 -49.9 2.7
endloop
endfacet
facet normal 0 -0.83 0.56
outer loop
vertex 101.8 -51.2 0.8
vertex 63.8 -49.9 2.7
vertex 63.8 -51.2 0.8
endloop
endfacet
facet normal 0 -0.98 0.21
outer loop
vertex 101.8 -49.9 2.7
vertex 101.8 -49.4 5
vertex 63.8 -49.4 5
endloop
endfacet
facet normal 0 -0.98 0.21
outer loop
vertex 101.8 -49.9 2.7
vertex 63.8 -49.4 5
vertex 63.8 -49.9 2.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -49.8 14.7
vertex 106.5 -53.5 16.1
vertex 106.5 -57.4 16.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -57.4 16.1
vertex 64 -53.5 16.1
vertex 64 -49.8 14.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -49.8 14.7
vertex 106.5 -57.4 16.1
vertex 106.5 -61.1 14.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -61.1 14.7
vertex 64 -57.4 16.1
vertex 64 -49.8 14.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -46.8 12.2
vertex 106.5 -49.8 14.7
vertex 106.5 -61.1 14.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -61.1 14.7
vertex 64 -49.8 14.7
vertex 64 -46.8 12.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -46.8 12.2
vertex 106.5 -61.1 14.7
vertex 106.5 -54 12.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -54 12.9
vertex 64 -61.1 14.7
vertex 64 -46.8 12.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -54 12.9
vertex 106.5 -61.1 14.7
vertex 106.5 -56.8 12.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -56.8 12.9
vertex 64 -61.1 14.7
vertex 64 -54 12.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -56.8 12.9
vertex 106.5 -61.1 14.7
vertex 106.5 -64 12.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -64 12.2
vertex 64 -61.1 14.7
vertex 64 -56.8 12.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -46.8 12.2
vertex 106.5 -54 12.9
vertex 106.5 -51.4 11.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -51.4 11.9
vertex 64 -54 12.9
vertex 64 -46.8 12.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -59.4 11.9
vertex 106.5 -56.8 12.9
vertex 106.5 -64 12.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -64 12.2
vertex 64 -56.8 12.9
vertex 64 -59.4 11.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -44.9 8.8
vertex 106.5 -46.8 12.2
vertex 106.5 -51.4 11.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -51.4 11.9
vertex 64 -46.8 12.2
vertex 64 -44.9 8.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -59.4 11.9
vertex 106.5 -64 12.2
vertex 106.5 -66 8.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -66 8.8
vertex 64 -64 12.2
vertex 64 -59.4 11.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -44.9 8.8
vertex 106.5 -51.4 11.9
vertex 106.5 -49.3 10.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -49.3 10.2
vertex 64 -51.4 11.9
vertex 64 -44.9 8.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -61.6 10.2
vertex 106.5 -59.4 11.9
vertex 106.5 -66 8.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -66 8.8
vertex 64 -59.4 11.9
vertex 64 -61.6 10.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -44.9 8.8
vertex 106.5 -49.3 10.2
vertex 106.5 -47.9 7.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -47.9 7.7
vertex 64 -49.3 10.2
vertex 64 -44.9 8.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -63 7.7
vertex 106.5 -61.6 10.2
vertex 106.5 -66 8.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -66 8.8
vertex 64 -61.6 10.2
vertex 64 -63 7.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -44.2 5
vertex 106.5 -44.9 8.8
vertex 106.5 -47.9 7.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -47.9 7.7
vertex 64 -44.9 8.8
vertex 64 -44.2 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -63 7.7
vertex 106.5 -66 8.8
vertex 106.5 -66.7 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -66.7 5
vertex 64 -66 8.8
vertex 64 -63 7.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -44.2 5
vertex 106.5 -47.9 7.7
vertex 106.5 -47.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -47.4 5
vertex 64 -47.9 7.7
vertex 64 -44.2 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -63.5 5
vertex 106.5 -63 7.7
vertex 106.5 -66.7 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -66.7 5
vertex 64 -63 7.7
vertex 64 -63.5 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -63.5 5
vertex 106.5 -66.7 5
vertex 106.5 -66 1.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -66 1.2
vertex 64 -66.7 5
vertex 64 -63.5 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -63 2.3
vertex 106.5 -63.5 5
vertex 106.5 -66 1.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -66 1.2
vertex 64 -63.5 5
vertex 64 -63 2.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -44.9 1.2
vertex 106.5 -44.2 5
vertex 106.5 -47.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -47.4 5
vertex 64 -44.2 5
vertex 64 -44.9 1.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -44.9 1.2
vertex 106.5 -47.4 5
vertex 106.5 -47.9 2.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -47.9 2.3
vertex 64 -47.4 5
vertex 64 -44.9 1.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -44.9 1.2
vertex 106.5 -47.9 2.3
vertex 106.5 -49.3 -0.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -49.3 -0.2
vertex 64 -47.9 2.3
vertex 64 -44.9 1.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -61.6 -0.2
vertex 106.5 -63 2.3
vertex 106.5 -66 1.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -66 1.2
vertex 64 -63 2.3
vertex 64 -61.6 -0.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -46.8 -2.2
vertex 106.5 -44.9 1.2
vertex 106.5 -49.3 -0.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -49.3 -0.2
vertex 64 -44.9 1.2
vertex 64 -46.8 -2.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -61.6 -0.2
vertex 106.5 -66 1.2
vertex 106.5 -64 -2.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -64 -2.2
vertex 64 -66 1.2
vertex 64 -61.6 -0.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -46.8 -2.2
vertex 106.5 -49.3 -0.2
vertex 106.5 -51.4 -1.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -51.4 -1.9
vertex 64 -49.3 -0.2
vertex 64 -46.8 -2.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -59.4 -1.9
vertex 106.5 -61.6 -0.2
vertex 106.5 -64 -2.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -64 -2.2
vertex 64 -61.6 -0.2
vertex 64 -59.4 -1.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -46.8 -2.2
vertex 106.5 -51.4 -1.9
vertex 106.5 -54 -2.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -54 -2.9
vertex 64 -51.4 -1.9
vertex 64 -46.8 -2.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -56.8 -2.9
vertex 106.5 -59.4 -1.9
vertex 106.5 -64 -2.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -64 -2.2
vertex 64 -59.4 -1.9
vertex 64 -56.8 -2.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -49.8 -4.7
vertex 106.5 -46.8 -2.2
vertex 106.5 -54 -2.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -54 -2.9
vertex 64 -46.8 -2.2
vertex 64 -49.8 -4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -56.8 -2.9
vertex 106.5 -64 -2.2
vertex 106.5 -61.1 -4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -61.1 -4.7
vertex 64 -64 -2.2
vertex 64 -56.8 -2.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -49.8 -4.7
vertex 106.5 -54 -2.9
vertex 106.5 -56.8 -2.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -56.8 -2.9
vertex 64 -54 -2.9
vertex 64 -49.8 -4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -49.8 -4.7
vertex 106.5 -56.8 -2.9
vertex 106.5 -61.1 -4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -61.1 -4.7
vertex 64 -56.8 -2.9
vertex 64 -49.8 -4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -53.5 -6.1
vertex 106.5 -49.8 -4.7
vertex 106.5 -61.1 -4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -61.1 -4.7
vertex 64 -49.8 -4.7
vertex 64 -53.5 -6.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 106.5 -53.5 -6.1
vertex 106.5 -61.1 -4.7
vertex 106.5 -57.4 -6.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 64 -57.4 -6.1
vertex 64 -61.1 -4.7
vertex 64 -53.5 -6.1
endloop
endfacet
facet normal 0 0.98 0.18
outer loop
vertex 64 -44.2 5
vertex 64 -44.9 8.8
vertex 106.5 -44.9 8.8
endloop
endfacet
facet normal 0 0.98 0.18
outer loop
vertex 64 -44.2 5
vertex 106.5 -44.9 8.8
vertex 106.5 -44.2 5
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex 64 -44.9 8.8
vertex 64 -46.8 12.2
vertex 106.5 -46.8 12.2
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex 64 -44.9 8.8
vertex 106.5 -46.8 12.2
vertex 106.5 -44.9 8.8
endloop
endfacet
facet normal 0 0.64 0.77
outer loop
vertex 64 -46.8 12.2
vertex 64 -49.8 14.7
vertex 106.5 -49.8 14.7
endloop
endfacet
facet normal 0 0.64 0.77
outer loop
vertex 64 -46.8 12.2
vertex 106.5 -49.8 14.7
vertex 106.5 -46.8 12.2
endloop
endfacet
facet normal 0 0.35 0.94
outer loop
vertex 64 -49.8 14.7
vertex 64 -53.5 16.1
vertex 106.5 -53.5 16.1
endloop
endfacet
facet normal 0 0.35 0.94
outer loop
vertex 64 -49.8 14.7
vertex 106.5 -53.5 16.1
vertex 106.5 -49.8 14.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 64 -53.5 16.1
vertex 64 -57.4 16.1
vertex 106.5 -57.4 16.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 64 -53.5 16.1
vertex 106.5 -57.4 16.1
vertex 106.5 -53.5 16.1
endloop
endfacet
facet normal 0 -0.35 0.94
outer loop
vertex 64 -57.4 16.1
vertex 64 -61.1 14.7
vertex 106.5 -61.1 14.7
endloop
endfacet
facet normal 0 -0.35 0.94
outer loop
vertex 64 -57.4 16.1
vertex 106.5 -61.1 14.7
vertex 106.5 -57.4 16.1
endloop
endfacet
facet normal 0 -0.65 0.76
outer loop
vertex 64 -61.1 14.7
vertex 64 -64 12.2
vertex 106.5 -64 12.2
endloop
endfacet
facet normal 0 -0.65 0.76
outer loop
vertex 64 -61.1 14.7
vertex 106.5 -64 12.2
vertex 106.5 -61.1 14.7
endloop
endfacet
facet normal 0 -0.86 0.51
outer loop
vertex 64 -64 12.2
vertex 64 -66 8.8
vertex 106.5 -66 8.8
endloop
endfacet
facet normal 0 -0.86 0.51
outer loop
vertex 64 -64 12.2
vertex 106.5 -66 8.8
vertex 106.5 -64 12.2
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex 64 -66 8.8
vertex 64 -66.7 5
vertex 106.5 -66.7 5
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex 64 -66 8.8
vertex 106.5 -66.7 5
vertex 106.5 -66 8.8
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex 64 -66.7 5
vertex 64 -66 1.2
vertex 106.5 -66 1.2
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex 64 -66.7 5
vertex 106.5 -66 1.2
vertex 106.5 -66.7 5
endloop
endfacet
facet normal 0 -0.86 -0.51
outer loop
vertex 64 -66 1.2
vertex 64 -64 -2.2
vertex 106.5 -64 -2.2
endloop
endfacet
facet normal 0 -0.86 -0.51
outer loop
vertex 64 -66 1.2
vertex 106.5 -64 -2.2
vertex 106.5 -66 1.2
endloop
endfacet
facet normal 0 -0.65 -0.76
outer loop
vertex 64 -64 -2.2
vertex 64 -61.1 -4.7
vertex 106.5 -61.1 -4.7
endloop
endfacet
facet normal 0 -0.65 -0.76
outer loop
vertex 64 -64 -2.2
vertex 106.5 -61.1 -4.7
vertex 106.5 -64 -2.2
endloop
endfacet
facet normal 0 -0.35 -0.94
outer loop
vertex 64 -61.1 -4.7
vertex 64 -57.4 -6.1
vertex 106.5 -57.4 -6.1
endloop
endfacet
facet normal 0 -0.35 -0.94
outer loop
vertex 64 -61.1 -4.7
vertex 106.5 -57.4 -6.1
vertex 106.5 -61.1 -4.7
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 64 -57.4 -6.1
vertex 64 -53.5 -6.1
vertex 106.5 -53.5 -6.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 64 -57.4 -6.1
vertex 106.5 -53.5 -6.1
vertex 106.5 -57.4 -6.1
endloop
endfacet
facet normal 0 0.35 -0.94
outer loop
vertex 64 -53.5 -6.1
vertex 64 -49.8 -4.7
vertex 106.5 -49.8 -4.7
endloop
endfacet
facet normal 0 0.35 -0.94
outer loop
vertex 64 -53.5 -6.1
vertex 106.5 -49.8 -4.7
vertex 106.5 -53.5 -6.1
endloop
endfacet
facet normal 0 0.64 -0.77
outer loop
vertex 64 -49.8 -4.7
vertex 64 -46.8 -2.2
vertex 106.5 -46.8 -2.2
endloop
endfacet
facet normal 0 0.64 -0.77
outer loop
vertex 64 -49.8 -4.7
vertex 106.5 -46.8 -2.2
vertex 106.5 -49.8 -4.7
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex 64 -46.8 -2.2
vertex 64 -44.9 1.2
vertex 106.5 -44.9 1.2
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex 64 -46.8 -2.2
vertex 106.5 -44.9 1.2
vertex 106.5 -46.8 -2.2
endloop
endfacet
facet normal 0 0.98 -0.18
outer loop
vertex 64 -44.9 1.2
vertex 64 -44.2 5
vertex 106.5 -44.2 5
endloop
endfacet
facet normal 0 0.98 -0.18
outer loop
vertex 64 -44.9 1.2
vertex 106.5 -44.2 5
vertex 106.5 -44.9 1.2
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex 106.5 -47.4 5
vertex 106.5 -47.9 7.7
vertex 64 -47.9 7.7
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex 106.5 -47.4 5
vertex 64 -47.9 7.7
vertex 64 -47.4 5
endloop
endfacet
facet normal 0 -0.87 -0.49
outer loop
vertex 106.5 -47.9 7.7
vertex 106.5 -49.3 10.2
vertex 64 -49.3 10.2
endloop
endfacet
facet normal 0 -0.87 -0.49
outer loop
vertex 106.5 -47.9 7.7
vertex 64 -49.3 10.2
vertex 64 -47.9 7.7
endloop
endfacet
facet normal 0 -0.63 -0.78
outer loop
vertex 106.5 -49.3 10.2
vertex 106.5 -51.4 11.9
vertex 64 -51.4 11.9
endloop
endfacet
facet normal 0 -0.63 -0.78
outer loop
vertex 106.5 -49.3 10.2
vertex 64 -51.4 11.9
vertex 64 -49.3 10.2
endloop
endfacet
facet normal 0 -0.36 -0.93
outer loop
vertex 106.5 -51.4 11.9
vertex 106.5 -54 12.9
vertex 64 -54 12.9
endloop
endfacet
facet normal 0 -0.36 -0.93
outer loop
vertex 106.5 -51.4 11.9
vertex 64 -54 12.9
vertex 64 -51.4 11.9
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 106.5 -54 12.9
vertex 106.5 -56.8 12.9
vertex 64 -56.8 12.9
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 106.5 -54 12.9
vertex 64 -56.8 12.9
vertex 64 -54 12.9
endloop
endfacet
facet normal 0 0.36 -0.93
outer loop
vertex 106.5 -56.8 12.9
vertex 106.5 -59.4 11.9
vertex 64 -59.4 11.9
endloop
endfacet
facet normal 0 0.36 -0.93
outer loop
vertex 106.5 -56.8 12.9
vertex 64 -59.4 11.9
vertex 64 -56.8 12.9
endloop
endfacet
facet normal 0 0.61 -0.79
outer loop
vertex 106.5 -59.4 11.9
vertex 106.5 -61.6 10.2
vertex 64 -61.6 10.2
endloop
endfacet
facet normal 0 0.61 -0.79
outer loop
vertex 106.5 -59.4 11.9
vertex 64 -61.6 10.2
vertex 64 -59.4 11.9
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex 106.5 -61.6 10.2
vertex 106.5 -63 7.7
vertex 64 -63 7.7
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex 106.5 -61.6 10.2
vertex 64 -63 7.7
vertex 64 -61.6 10.2
endloop
endfacet
facet normal 0 0.98 -0.18
outer loop
vertex 106.5 -63 7.7
vertex 106.5 -63.5 5
vertex 64 -63.5 5
endloop
endfacet
facet normal 0 0.98 -0.18
outer loop
vertex 106.5 -63 7.7
vertex 64 -63.5 5
vertex 64 -63 7.7
endloop
endfacet
facet normal 0 0.98 0.18
outer loop
vertex 106.5 -63.5 5
vertex 106.5 -63 2.3
vertex 64 -63 2.3
endloop
endfacet
facet normal 0 0.98 0.18
outer loop
vertex 106.5 -63.5 5
vertex 64 -63 2.3
vertex 64 -63.5 5
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex 106.5 -63 2.3
vertex 106.5 -61.6 -0.2
vertex 64 -61.6 -0.2
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex 106.5 -63 2.3
vertex 64 -61.6 -0.2
vertex 64 -63 2.3
endloop
endfacet
facet normal 0 0.61 0.79
outer loop
vertex 106.5 -61.6 -0.2
vertex 106.5 -59.4 -1.9
vertex 64 -59.4 -1.9
endloop
endfacet
facet normal 0 0.61 0.79
outer loop
vertex 106.5 -61.6 -0.2
vertex 64 -59.4 -1.9
vertex 64 -61.6 -0.2
endloop
endfacet
facet normal 0 0.36 0.93
outer loop
vertex 106.5 -59.4 -1.9
vertex 106.5 -56.8 -2.9
vertex 64 -56.8 -2.9
endloop
endfacet
facet normal 0 0.36 0.93
outer loop
vertex 106.5 -59.4 -1.9
vertex 64 -56.8 -2.9
vertex 64 -59.4 -1.9
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 106.5 -56.8 -2.9
vertex 106.5 -54 -2.9
vertex 64 -54 -2.9
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 106.5 -56.8 -2.9
vertex 64 -54 -2.9
vertex 64 -56.8 -2.9
endloop
endfacet
facet normal 0 -0.36 0.93
outer loop
vertex 106.5 -54 -2.9
vertex 106.5 -51.4 -1.9
vertex 64 -51.4 -1.9
endloop
endfacet
facet normal 0 -0.36 0.93
outer loop
vertex 106.5 -54 -2.9
vertex 64 -51.4 -1.9
vertex 64 -54 -2.9
endloop
endfacet
facet normal 0 -0.63 0.78
outer loop
vertex 106.5 -51.4 -1.9
vertex 106.5 -49.3 -0.2
vertex 64 -49.3 -0.2
endloop
endfacet
facet normal 0 -0.63 0.78
outer loop
vertex 106.5 -51.4 -1.9
vertex 64 -49.3 -0.2
vertex 64 -51.4 -1.9
endloop
endfacet
facet normal 0 -0.87 0.49
outer loop
vertex 106.5 -49.3 -0.2
vertex 106.5 -47.9 2.3
vertex 64 -47.9 2.3
endloop
endfacet
facet normal 0 -0.87 0.49
outer loop
vertex 106.5 -49.3 -0.2
vertex 64 -47.9 2.3
vertex 64 -49.3 -0.2
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex 106.5 -47.9 2.3
vertex 106.5 -47.4 5
vertex 64 -47.4 5
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex 106.5 -47.9 2.3
vertex 64 -47.4 5
vertex 64 -47.9 2.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -51.8 -58.7 10
vertex -51.8 -52.2 10
vertex -51.8 -49.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -51.8 -61.4 5
vertex -51.8 -58.7 10
vertex -51.8 -49.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -51.8 -58.7 0
vertex -51.8 -61.4 5
vertex -51.8 -49.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -51.8 -58.7 0
vertex -51.8 -49.4 5
vertex -51.8 -52.2 0
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex -51.8 -52.2 0
vertex -51.8 -49.4 5
vertex -37 -49.4 5
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex -51.8 -52.2 0
vertex -37 -49.4 5
vertex -37 -52.2 0
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex -51.8 -49.4 5
vertex -51.8 -52.2 10
vertex -37 -52.2 10
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex -51.8 -49.4 5
vertex -37 -52.2 10
vertex -37 -49.4 5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -51.8 -52.2 10
vertex -51.8 -58.7 10
vertex -37 -58.7 10
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -51.8 -52.2 10
vertex -37 -58.7 10
vertex -37 -52.2 10
endloop
endfacet
facet normal 0 -0.88 0.48
outer loop
vertex -51.8 -58.7 10
vertex -51.8 -61.4 5
vertex -37 -61.4 5
endloop
endfacet
facet normal 0 -0.88 0.48
outer loop
vertex -51.8 -58.7 10
vertex -37 -61.4 5
vertex -37 -58.7 10
endloop
endfacet
facet normal 0 -0.88 -0.48
outer loop
vertex -51.8 -61.4 5
vertex -51.8 -58.7 0
vertex -37 -58.7 0
endloop
endfacet
facet normal 0 -0.88 -0.48
outer loop
vertex -51.8 -61.4 5
vertex -37 -58.7 0
vertex -37 -61.4 5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.8 -58.7 0
vertex -51.8 -52.2 0
vertex -37 -52.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.8 -58.7 0
vertex -37 -52.2 0
vertex -37 -58.7 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -57 -61.4 0
vertex -57 -61.4 10
vertex -57 -49.4 10
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -57 -61.4 0
vertex -57 -49.4 10
vertex -57 -49.4 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -57 -49.4 0
vertex -57 -49.4 10
vertex -56.2 -49.4 10
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -57 -49.4 0
vertex -56.2 -49.4 10
vertex -56.2 -49.4 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -56.2 -49.4 0
vertex -56.2 -49.4 10
vertex -56.2 -61.4 10
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -56.2 -49.4 0
vertex -56.2 -61.4 10
vertex -56.2 -61.4 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -56.2 -61.4 0
vertex -56.2 -61.4 10
vertex -57 -61.4 10
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -56.2 -61.4 0
vertex -57 -61.4 10
vertex -57 -61.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -57 -49.4 0
vertex -56.2 -49.4 0
vertex -56.2 -61.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -57 -49.4 0
vertex -56.2 -61.4 0
vertex -57 -61.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -56.2 -49.4 10
vertex -57 -49.4 10
vertex -57 -61.4 10
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -56.2 -49.4 10
vertex -57 -61.4 10
vertex -56.2 -61.4 10
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -61 -61.4 0
vertex -61 -61.4 10
vertex -61 -49.4 10
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -61 -61.4 0
vertex -61 -49.4 10
vertex -61 -49.4 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -61 -49.4 0
vertex -61 -49.4 10
vertex -60.2 -49.4 10
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -61 -49.4 0
vertex -60.2 -49.4 10
vertex -60.2 -49.4 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -60.2 -49.4 0
vertex -60.2 -49.4 10
vertex -60.2 -61.4 10
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -60.2 -49.4 0
vertex -60.2 -61.4 10
vertex -60.2 -61.4 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -60.2 -61.4 0
vertex -60.2 -61.4 10
vertex -61 -61.4 10
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -60.2 -61.4 0
vertex -61 -61.4 10
vertex -61 -61.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -61 -49.4 0
vertex -60.2 -49.4 0
vertex -60.2 -61.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -61 -49.4 0
vertex -60.2 -61.4 0
vertex -61 -61.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -60.2 -49.4 10
vertex -61 -49.4 10
vertex -61 -61.4 10
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -60.2 -49.4 10
vertex -61 -61.4 10
vertex -60.2 -61.4 10
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57 -53.2 7.3
vertex -57 -55.4 8.2
vertex -57 -57.7 7.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -60.2 -57.7 7.3
vertex -60.2 -55.4 8.2
vertex -60.2 -53.2 7.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57 -52.2 5
vertex -57 -53.2 7.3
vertex -57 -57.7 7.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -60.2 -57.7 7.3
vertex -60.2 -53.2 7.3
vertex -60.2 -52.2 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57 -52.2 5
vertex -57 -57.7 7.3
vertex -57 -58.6 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -60.2 -58.6 5
vertex -60.2 -57.7 7.3
vertex -60.2 -52.2 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57 -52.2 5
vertex -57 -58.6 5
vertex -57 -57.7 2.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -60.2 -57.7 2.7
vertex -60.2 -58.6 5
vertex -60.2 -52.2 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57 -53.2 2.7
vertex -57 -52.2 5
vertex -57 -57.7 2.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -60.2 -57.7 2.7
vertex -60.2 -52.2 5
vertex -60.2 -53.2 2.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57 -55.4 1.8
vertex -57 -53.2 2.7
vertex -57 -57.7 2.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -60.2 -57.7 2.7
vertex -60.2 -53.2 2.7
vertex -60.2 -55.4 1.8
endloop
endfacet
facet normal 0 0.92 0.4
outer loop
vertex -60.2 -52.2 5
vertex -60.2 -53.2 7.3
vertex -57 -53.2 7.3
endloop
endfacet
facet normal 0 0.92 0.4
outer loop
vertex -60.2 -52.2 5
vertex -57 -53.2 7.3
vertex -57 -52.2 5
endloop
endfacet
facet normal 0 0.38 0.93
outer loop
vertex -60.2 -53.2 7.3
vertex -60.2 -55.4 8.2
vertex -57 -55.4 8.2
endloop
endfacet
facet normal 0 0.38 0.93
outer loop
vertex -60.2 -53.2 7.3
vertex -57 -55.4 8.2
vertex -57 -53.2 7.3
endloop
endfacet
facet normal 0 -0.36 0.93
outer loop
vertex -60.2 -55.4 8.2
vertex -60.2 -57.7 7.3
vertex -57 -57.7 7.3
endloop
endfacet
facet normal 0 -0.36 0.93
outer loop
vertex -60.2 -55.4 8.2
vertex -57 -57.7 7.3
vertex -57 -55.4 8.2
endloop
endfacet
facet normal 0 -0.93 0.36
outer loop
vertex -60.2 -57.7 7.3
vertex -60.2 -58.6 5
vertex -57 -58.6 5
endloop
endfacet
facet normal 0 -0.93 0.36
outer loop
vertex -60.2 -57.7 7.3
vertex -57 -58.6 5
vertex -57 -57.7 7.3
endloop
endfacet
facet normal 0 -0.93 -0.36
outer loop
vertex -60.2 -58.6 5
vertex -60.2 -57.7 2.7
vertex -57 -57.7 2.7
endloop
endfacet
facet normal 0 -0.93 -0.36
outer loop
vertex -60.2 -58.6 5
vertex -57 -57.7 2.7
vertex -57 -58.6 5
endloop
endfacet
facet normal 0 -0.36 -0.93
outer loop
vertex -60.2 -57.7 2.7
vertex -60.2 -55.4 1.8
vertex -57 -55.4 1.8
endloop
endfacet
facet normal 0 -0.36 -0.93
outer loop
vertex -60.2 -57.7 2.7
vertex -57 -55.4 1.8
vertex -57 -57.7 2.7
endloop
endfacet
facet normal 0 0.38 -0.93
outer loop
vertex -60.2 -55.4 1.8
vertex -60.2 -53.2 2.7
vertex -57 -53.2 2.7
endloop
endfacet
facet normal 0 0.38 -0.93
outer loop
vertex -60.2 -55.4 1.8
vertex -57 -53.2 2.7
vertex -57 -55.4 1.8
endloop
endfacet
facet normal 0 0.92 -0.4
outer loop
vertex -60.2 -53.2 2.7
vertex -60.2 -52.2 5
vertex -57 -52.2 5
endloop
endfacet
facet normal 0 0.92 -0.4
outer loop
vertex -60.2 -53.2 2.7
vertex -57 -52.2 5
vertex -57 -53.2 2.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57.2 -56.2 8.3
vertex -57.2 -58 9.1
vertex -57.2 -59.9 8.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -58.6 -59.9 8.3
vertex -58.6 -58 9.1
vertex -58.6 -56.2 8.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57.2 -55.4 6.5
vertex -57.2 -56.2 8.3
vertex -57.2 -59.9 8.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -58.6 -59.9 8.3
vertex -58.6 -56.2 8.3
vertex -58.6 -55.4 6.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57.2 -55.4 6.5
vertex -57.2 -59.9 8.3
vertex -57.2 -60.6 6.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -58.6 -60.6 6.5
vertex -58.6 -59.9 8.3
vertex -58.6 -55.4 6.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57.2 -55.4 6.5
vertex -57.2 -60.6 6.5
vertex -57.2 -59.9 4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -58.6 -59.9 4.7
vertex -58.6 -60.6 6.5
vertex -58.6 -55.4 6.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57.2 -56.2 4.7
vertex -57.2 -55.4 6.5
vertex -57.2 -59.9 4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -58.6 -59.9 4.7
vertex -58.6 -55.4 6.5
vertex -58.6 -56.2 4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -57.2 -58 3.9
vertex -57.2 -56.2 4.7
vertex -57.2 -59.9 4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -58.6 -59.9 4.7
vertex -58.6 -56.2 4.7
vertex -58.6 -58 3.9
endloop
endfacet
facet normal 0 0.91 0.41
outer loop
vertex -58.6 -55.4 6.5
vertex -58.6 -56.2 8.3
vertex -57.2 -56.2 8.3
endloop
endfacet
facet normal 0 0.91 0.41
outer loop
vertex -58.6 -55.4 6.5
vertex -57.2 -56.2 8.3
vertex -57.2 -55.4 6.5
endloop
endfacet
facet normal 0 0.41 0.91
outer loop
vertex -58.6 -56.2 8.3
vertex -58.6 -58 9.1
vertex -57.2 -58 9.1
endloop
endfacet
facet normal 0 0.41 0.91
outer loop
vertex -58.6 -56.2 8.3
vertex -57.2 -58 9.1
vertex -57.2 -56.2 8.3
endloop
endfacet
facet normal 0 -0.39 0.92
outer loop
vertex -58.6 -58 9.1
vertex -58.6 -59.9 8.3
vertex -57.2 -59.9 8.3
endloop
endfacet
facet normal 0 -0.39 0.92
outer loop
vertex -58.6 -58 9.1
vertex -57.2 -59.9 8.3
vertex -57.2 -58 9.1
endloop
endfacet
facet normal 0 -0.93 0.36
outer loop
vertex -58.6 -59.9 8.3
vertex -58.6 -60.6 6.5
vertex -57.2 -60.6 6.5
endloop
endfacet
facet normal 0 -0.93 0.36
outer loop
vertex -58.6 -59.9 8.3
vertex -57.2 -60.6 6.5
vertex -57.2 -59.9 8.3
endloop
endfacet
facet normal 0 -0.93 -0.36
outer loop
vertex -58.6 -60.6 6.5
vertex -58.6 -59.9 4.7
vertex -57.2 -59.9 4.7
endloop
endfacet
facet normal 0 -0.93 -0.36
outer loop
vertex -58.6 -60.6 6.5
vertex -57.2 -59.9 4.7
vertex -57.2 -60.6 6.5
endloop
endfacet
facet normal 0 -0.39 -0.92
outer loop
vertex -58.6 -59.9 4.7
vertex -58.6 -58 3.9
vertex -57.2 -58 3.9
endloop
endfacet
facet normal 0 -0.39 -0.92
outer loop
vertex -58.6 -59.9 4.7
vertex -57.2 -58 3.9
vertex -57.2 -59.9 4.7
endloop
endfacet
facet normal 0 0.41 -0.91
outer loop
vertex -58.6 -58 3.9
vertex -58.6 -56.2 4.7
vertex -57.2 -56.2 4.7
endloop
endfacet
facet normal 0 0.41 -0.91
outer loop
vertex -58.6 -58 3.9
vertex -57.2 -56.2 4.7
vertex -57.2 -58 3.9
endloop
endfacet
facet normal 0 0.91 -0.41
outer loop
vertex -58.6 -56.2 4.7
vertex -58.6 -55.4 6.5
vertex -57.2 -55.4 6.5
endloop
endfacet
facet normal 0 0.91 -0.41
outer loop
vertex -58.6 -56.2 4.7
vertex -57.2 -55.4 6.5
vertex -57.2 -56.2 4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -60 -54.4 6.1
vertex -60 -55.4 6.5
vertex -60 -56.5 6.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -72 -56.5 6.1
vertex -72 -55.4 6.5
vertex -72 -54.4 6.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -60 -53.9 5
vertex -60 -54.4 6.1
vertex -60 -56.5 6.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -72 -56.5 6.1
vertex -72 -54.4 6.1
vertex -72 -53.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -60 -53.9 5
vertex -60 -56.5 6.1
vertex -60 -56.9 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -72 -56.9 5
vertex -72 -56.5 6.1
vertex -72 -53.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -60 -53.9 5
vertex -60 -56.9 5
vertex -60 -56.5 3.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -72 -56.5 3.9
vertex -72 -56.9 5
vertex -72 -53.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -60 -54.4 3.9
vertex -60 -53.9 5
vertex -60 -56.5 3.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -72 -56.5 3.9
vertex -72 -53.9 5
vertex -72 -54.4 3.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -60 -55.4 3.5
vertex -60 -54.4 3.9
vertex -60 -56.5 3.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -72 -56.5 3.9
vertex -72 -54.4 3.9
vertex -72 -55.4 3.5
endloop
endfacet
facet normal 0 0.91 0.41
outer loop
vertex -72 -53.9 5
vertex -72 -54.4 6.1
vertex -60 -54.4 6.1
endloop
endfacet
facet normal 0 0.91 0.41
outer loop
vertex -72 -53.9 5
vertex -60 -54.4 6.1
vertex -60 -53.9 5
endloop
endfacet
facet normal 0 0.37 0.93
outer loop
vertex -72 -54.4 6.1
vertex -72 -55.4 6.5
vertex -60 -55.4 6.5
endloop
endfacet
facet normal 0 0.37 0.93
outer loop
vertex -72 -54.4 6.1
vertex -60 -55.4 6.5
vertex -60 -54.4 6.1
endloop
endfacet
facet normal 0 -0.34 0.94
outer loop
vertex -72 -55.4 6.5
vertex -72 -56.5 6.1
vertex -60 -56.5 6.1
endloop
endfacet
facet normal 0 -0.34 0.94
outer loop
vertex -72 -55.4 6.5
vertex -60 -56.5 6.1
vertex -60 -55.4 6.5
endloop
endfacet
facet normal 0 -0.94 0.34
outer loop
vertex -72 -56.5 6.1
vertex -72 -56.9 5
vertex -60 -56.9 5
endloop
endfacet
facet normal 0 -0.94 0.34
outer loop
vertex -72 -56.5 6.1
vertex -60 -56.9 5
vertex -60 -56.5 6.1
endloop
endfacet
facet normal 0 -0.94 -0.34
outer loop
vertex -72 -56.9 5
vertex -72 -56.5 3.9
vertex -60 -56.5 3.9
endloop
endfacet
facet normal 0 -0.94 -0.34
outer loop
vertex -72 -56.9 5
vertex -60 -56.5 3.9
vertex -60 -56.9 5
endloop
endfacet
facet normal 0 -0.34 -0.94
outer loop
vertex -72 -56.5 3.9
vertex -72 -55.4 3.5
vertex -60 -55.4 3.5
endloop
endfacet
facet normal 0 -0.34 -0.94
outer loop
vertex -72 -56.5 3.9
vertex -60 -55.4 3.5
vertex -60 -56.5 3.9
endloop
endfacet
facet normal 0 0.37 -0.93
outer loop
vertex -72 -55.4 3.5
vertex -72 -54.4 3.9
vertex -60 -54.4 3.9
endloop
endfacet
facet normal 0 0.37 -0.93
outer loop
vertex -72 -55.4 3.5
vertex -60 -54.4 3.9
vertex -60 -55.4 3.5
endloop
endfacet
facet normal 0 0.91 -0.41
outer loop
vertex -72 -54.4 3.9
vertex -72 -53.9 5
vertex -60 -53.9 5
endloop
endfacet
facet normal 0 0.91 -0.41
outer loop
vertex -72 -54.4 3.9
vertex -60 -53.9 5
vertex -60 -54.4 3.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -56.4 -62.4 0
vertex -56.4 -62.4 11.3
vertex -56.4 -48.4 11.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -56.4 -62.4 0
vertex -56.4 -48.4 11.3
vertex -56.4 -48.4 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -56.4 -48.4 0
vertex -56.4 -48.4 11.3
vertex -44 -48.4 11.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -56.4 -48.4 0
vertex -44 -48.4 11.3
vertex -44 -48.4 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -44 -48.4 0
vertex -44 -48.4 11.3
vertex -44 -62.4 11.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -44 -48.4 0
vertex -44 -62.4 11.3
vertex -44 -62.4 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -44 -62.4 0
vertex -44 -62.4 11.3
vertex -56.4 -62.4 11.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -44 -62.4 0
vertex -56.4 -62.4 11.3
vertex -56.4 -62.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -56.4 -48.4 0
vertex -44 -48.4 0
vertex -44 -62.4 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -56.4 -48.4 0
vertex -44 -62.4 0
vertex -56.4 -62.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44 -48.4 11.3
vertex -56.4 -48.4 11.3
vertex -56.4 -62.4 11.3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44 -48.4 11.3
vertex -56.4 -62.4 11.3
vertex -44 -62.4 11.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -49.3 -67.1 0
vertex -49.3 -67.1 2.5
vertex -49.3 -43.7 2.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -49.3 -67.1 0
vertex -49.3 -43.7 2.5
vertex -49.3 -43.7 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -43.9 -43.7 0
vertex -43.9 -43.7 2.5
vertex -43.9 -67.1 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -43.9 -43.7 0
vertex -43.9 -67.1 2.5
vertex -43.9 -67.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -43.9 -43.7 2.5
vertex -49.3 -43.7 2.5
vertex -49.3 -67.1 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -43.9 -43.7 2.5
vertex -49.3 -67.1 2.5
vertex -43.9 -67.1 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.2 -46.5 4.1
vertex -45.3 -44.5 4.1
vertex -47.7 -44.5 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.7 -44.5 2.5
vertex -45.3 -44.5 2.5
vertex -44.2 -46.5 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.2 -46.5 4.1
vertex -47.7 -44.5 4.1
vertex -48.8 -46.5 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -48.8 -46.5 2.5
vertex -47.7 -44.5 2.5
vertex -44.2 -46.5 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.3 -48.5 4.1
vertex -44.2 -46.5 4.1
vertex -48.8 -46.5 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -48.8 -46.5 2.5
vertex -44.2 -46.5 2.5
vertex -45.3 -48.5 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.3 -48.5 4.1
vertex -48.8 -46.5 4.1
vertex -47.7 -48.5 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.7 -48.5 2.5
vertex -48.8 -46.5 2.5
vertex -45.3 -48.5 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.2 -64.4 4.1
vertex -45.3 -62.4 4.1
vertex -47.7 -62.4 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.7 -62.4 2.5
vertex -45.3 -62.4 2.5
vertex -44.2 -64.4 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.2 -64.4 4.1
vertex -47.7 -62.4 4.1
vertex -48.8 -64.4 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -48.8 -64.4 2.5
vertex -47.7 -62.4 2.5
vertex -44.2 -64.4 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.3 -66.4 4.1
vertex -44.2 -64.4 4.1
vertex -48.8 -64.4 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -48.8 -64.4 2.5
vertex -44.2 -64.4 2.5
vertex -45.3 -66.4 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.3 -66.4 4.1
vertex -48.8 -64.4 4.1
vertex -47.7 -66.4 4.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.7 -66.4 2.5
vertex -48.8 -64.4 2.5
vertex -45.3 -66.4 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -52.2 12.9
vertex -61.8 -55.4 13.5
vertex -61.8 -58.7 12.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -58.7 12.9
vertex -63.8 -55.4 13.5
vertex -63.8 -52.2 12.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -49.4 11
vertex -61.8 -52.2 12.9
vertex -61.8 -58.7 12.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -58.7 12.9
vertex -63.8 -52.2 12.9
vertex -63.8 -49.4 11
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -49.4 11
vertex -61.8 -58.7 12.9
vertex -61.8 -61.4 11
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -61.4 11
vertex -63.8 -58.7 12.9
vertex -63.8 -49.4 11
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -47.6 8.3
vertex -61.8 -49.4 11
vertex -61.8 -61.4 11
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -61.4 11
vertex -63.8 -49.4 11
vertex -63.8 -47.6 8.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -47.6 8.3
vertex -61.8 -61.4 11
vertex -61.8 -63.3 8.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -63.3 8.3
vertex -63.8 -61.4 11
vertex -63.8 -47.6 8.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -46.9 5
vertex -61.8 -47.6 8.3
vertex -61.8 -63.3 8.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -63.3 8.3
vertex -63.8 -47.6 8.3
vertex -63.8 -46.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -46.9 5
vertex -61.8 -63.3 8.3
vertex -61.8 -63.9 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -63.9 5
vertex -63.8 -63.3 8.3
vertex -63.8 -46.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -46.9 5
vertex -61.8 -63.9 5
vertex -61.8 -63.3 1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -63.3 1.7
vertex -63.8 -63.9 5
vertex -63.8 -46.9 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -47.6 1.7
vertex -61.8 -46.9 5
vertex -61.8 -63.3 1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -63.3 1.7
vertex -63.8 -46.9 5
vertex -63.8 -47.6 1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -49.4 -1
vertex -61.8 -47.6 1.7
vertex -61.8 -63.3 1.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -63.3 1.7
vertex -63.8 -47.6 1.7
vertex -63.8 -49.4 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -49.4 -1
vertex -61.8 -63.3 1.7
vertex -61.8 -61.4 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -61.4 -1
vertex -63.8 -63.3 1.7
vertex -63.8 -49.4 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -52.2 -2.9
vertex -61.8 -49.4 -1
vertex -61.8 -61.4 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -61.4 -1
vertex -63.8 -49.4 -1
vertex -63.8 -52.2 -2.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -52.2 -2.9
vertex -61.8 -61.4 -1
vertex -61.8 -58.7 -2.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -58.7 -2.9
vertex -63.8 -61.4 -1
vertex -63.8 -52.2 -2.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -61.8 -55.4 -3.5
vertex -61.8 -52.2 -2.9
vertex -61.8 -58.7 -2.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -63.8 -58.7 -2.9
vertex -63.8 -52.2 -2.9
vertex -63.8 -55.4 -3.5
endloop
endfacet
facet normal 0 0.98 0.21
outer loop
vertex -63.8 -46.9 5
vertex -63.8 -47.6 8.3
vertex -61.8 -47.6 8.3
endloop
endfacet
facet normal 0 0.98 0.21
outer loop
vertex -63.8 -46.9 5
vertex -61.8 -47.6 8.3
vertex -61.8 -46.9 5
endloop
endfacet
facet normal 0 0.83 0.55
outer loop
vertex -63.8 -47.6 8.3
vertex -63.8 -49.4 11
vertex -61.8 -49.4 11
endloop
endfacet
facet normal 0 0.83 0.55
outer loop
vertex -63.8 -47.6 8.3
vertex -61.8 -49.4 11
vertex -61.8 -47.6 8.3
endloop
endfacet
facet normal 0 0.56 0.83
outer loop
vertex -63.8 -49.4 11
vertex -63.8 -52.2 12.9
vertex -61.8 -52.2 12.9
endloop
endfacet
facet normal 0 0.56 0.83
outer loop
vertex -63.8 -49.4 11
vertex -61.8 -52.2 12.9
vertex -61.8 -49.4 11
endloop
endfacet
facet normal 0 0.18 0.98
outer loop
vertex -63.8 -52.2 12.9
vertex -63.8 -55.4 13.5
vertex -61.8 -55.4 13.5
endloop
endfacet
facet normal 0 0.18 0.98
outer loop
vertex -63.8 -52.2 12.9
vertex -61.8 -55.4 13.5
vertex -61.8 -52.2 12.9
endloop
endfacet
facet normal 0 -0.18 0.98
outer loop
vertex -63.8 -55.4 13.5
vertex -63.8 -58.7 12.9
vertex -61.8 -58.7 12.9
endloop
endfacet
facet normal 0 -0.18 0.98
outer loop
vertex -63.8 -55.4 13.5
vertex -61.8 -58.7 12.9
vertex -61.8 -55.4 13.5
endloop
endfacet
facet normal 0 -0.58 0.82
outer loop
vertex -63.8 -58.7 12.9
vertex -63.8 -61.4 11
vertex -61.8 -61.4 11
endloop
endfacet
facet normal 0 -0.58 0.82
outer loop
vertex -63.8 -58.7 12.9
vertex -61.8 -61.4 11
vertex -61.8 -58.7 12.9
endloop
endfacet
facet normal 0 -0.82 0.58
outer loop
vertex -63.8 -61.4 11
vertex -63.8 -63.3 8.3
vertex -61.8 -63.3 8.3
endloop
endfacet
facet normal 0 -0.82 0.58
outer loop
vertex -63.8 -61.4 11
vertex -61.8 -63.3 8.3
vertex -61.8 -61.4 11
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex -63.8 -63.3 8.3
vertex -63.8 -63.9 5
vertex -61.8 -63.9 5
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex -63.8 -63.3 8.3
vertex -61.8 -63.9 5
vertex -61.8 -63.3 8.3
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex -63.8 -63.9 5
vertex -63.8 -63.3 1.7
vertex -61.8 -63.3 1.7
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex -63.8 -63.9 5
vertex -61.8 -63.3 1.7
vertex -61.8 -63.9 5
endloop
endfacet
facet normal 0 -0.82 -0.58
outer loop
vertex -63.8 -63.3 1.7
vertex -63.8 -61.4 -1
vertex -61.8 -61.4 -1
endloop
endfacet
facet normal 0 -0.82 -0.58
outer loop
vertex -63.8 -63.3 1.7
vertex -61.8 -61.4 -1
vertex -61.8 -63.3 1.7
endloop
endfacet
facet normal 0 -0.58 -0.82
outer loop
vertex -63.8 -61.4 -1
vertex -63.8 -58.7 -2.9
vertex -61.8 -58.7 -2.9
endloop
endfacet
facet normal 0 -0.58 -0.82
outer loop
vertex -63.8 -61.4 -1
vertex -61.8 -58.7 -2.9
vertex -61.8 -61.4 -1
endloop
endfacet
facet normal 0 -0.18 -0.98
outer loop
vertex -63.8 -58.7 -2.9
vertex -63.8 -55.4 -3.5
vertex -61.8 -55.4 -3.5
endloop
endfacet
facet normal 0 -0.18 -0.98
outer loop
vertex -63.8 -58.7 -2.9
vertex -61.8 -55.4 -3.5
vertex -61.8 -58.7 -2.9
endloop
endfacet
facet normal 0 0.18 -0.98
outer loop
vertex -63.8 -55.4 -3.5
vertex -63.8 -52.2 -2.9
vertex -61.8 -52.2 -2.9
endloop
endfacet
facet normal 0 0.18 -0.98
outer loop
vertex -63.8 -55.4 -3.5
vertex -61.8 -52.2 -2.9
vertex -61.8 -55.4 -3.5
endloop
endfacet
facet normal 0 0.56 -0.83
outer loop
vertex -63.8 -52.2 -2.9
vertex -63.8 -49.4 -1
vertex -61.8 -49.4 -1
endloop
endfacet
facet normal 0 0.56 -0.83
outer loop
vertex -63.8 -52.2 -2.9
vertex -61.8 -49.4 -1
vertex -61.8 -52.2 -2.9
endloop
endfacet
facet normal 0 0.83 -0.55
outer loop
vertex -63.8 -49.4 -1
vertex -63.8 -47.6 1.7
vertex -61.8 -47.6 1.7
endloop
endfacet
facet normal 0 0.83 -0.55
outer loop
vertex -63.8 -49.4 -1
vertex -61.8 -47.6 1.7
vertex -61.8 -49.4 -1
endloop
endfacet
facet normal 0 0.98 -0.21
outer loop
vertex -63.8 -47.6 1.7
vertex -63.8 -46.9 5
vertex -61.8 -46.9 5
endloop
endfacet
facet normal 0 0.98 -0.21
outer loop
vertex -63.8 -47.6 1.7
vertex -61.8 -46.9 5
vertex -61.8 -47.6 1.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -52.4 12.4
vertex -63.8 -55.4 13
vertex -63.8 -58.5 12.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -58.5 12.4
vertex -101.8 -55.4 13
vertex -101.8 -52.4 12.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -49.8 10.7
vertex -63.8 -52.4 12.4
vertex -63.8 -58.5 12.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -58.5 12.4
vertex -101.8 -52.4 12.4
vertex -101.8 -49.8 10.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -49.8 10.7
vertex -63.8 -58.5 12.4
vertex -63.8 -55.4 11
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -55.4 11
vertex -101.8 -58.5 12.4
vertex -101.8 -49.8 10.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -55.4 11
vertex -63.8 -58.5 12.4
vertex -63.8 -61.1 10.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -61.1 10.7
vertex -101.8 -58.5 12.4
vertex -101.8 -55.4 11
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -49.8 10.7
vertex -63.8 -55.4 11
vertex -63.8 -53.1 10.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -53.1 10.5
vertex -101.8 -55.4 11
vertex -101.8 -49.8 10.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -57.7 10.5
vertex -63.8 -55.4 11
vertex -63.8 -61.1 10.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -61.1 10.7
vertex -101.8 -55.4 11
vertex -101.8 -57.7 10.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -48 8.1
vertex -63.8 -49.8 10.7
vertex -63.8 -53.1 10.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -53.1 10.5
vertex -101.8 -49.8 10.7
vertex -101.8 -48 8.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -57.7 10.5
vertex -63.8 -61.1 10.7
vertex -63.8 -62.8 8.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -62.8 8.1
vertex -101.8 -61.1 10.7
vertex -101.8 -57.7 10.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -48 8.1
vertex -63.8 -53.1 10.5
vertex -63.8 -51.2 9.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -51.2 9.2
vertex -101.8 -53.1 10.5
vertex -101.8 -48 8.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -59.7 9.2
vertex -63.8 -57.7 10.5
vertex -63.8 -62.8 8.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -62.8 8.1
vertex -101.8 -57.7 10.5
vertex -101.8 -59.7 9.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -48 8.1
vertex -63.8 -51.2 9.2
vertex -63.8 -49.9 7.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -49.9 7.3
vertex -101.8 -51.2 9.2
vertex -101.8 -48 8.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -61 7.3
vertex -63.8 -59.7 9.2
vertex -63.8 -62.8 8.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -62.8 8.1
vertex -101.8 -59.7 9.2
vertex -101.8 -61 7.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -47.4 5
vertex -63.8 -48 8.1
vertex -63.8 -49.9 7.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -49.9 7.3
vertex -101.8 -48 8.1
vertex -101.8 -47.4 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -61 7.3
vertex -63.8 -62.8 8.1
vertex -63.8 -63.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -63.4 5
vertex -101.8 -62.8 8.1
vertex -101.8 -61 7.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -47.4 5
vertex -63.8 -49.9 7.3
vertex -63.8 -49.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -49.4 5
vertex -101.8 -49.9 7.3
vertex -101.8 -47.4 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -61.4 5
vertex -63.8 -61 7.3
vertex -63.8 -63.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -63.4 5
vertex -101.8 -61 7.3
vertex -101.8 -61.4 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -61.4 5
vertex -63.8 -63.4 5
vertex -63.8 -62.8 1.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -62.8 1.9
vertex -101.8 -63.4 5
vertex -101.8 -61.4 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -61 2.7
vertex -63.8 -61.4 5
vertex -63.8 -62.8 1.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -62.8 1.9
vertex -101.8 -61.4 5
vertex -101.8 -61 2.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -48 1.9
vertex -63.8 -47.4 5
vertex -63.8 -49.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -49.4 5
vertex -101.8 -47.4 5
vertex -101.8 -48 1.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -48 1.9
vertex -63.8 -49.4 5
vertex -63.8 -49.9 2.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -49.9 2.7
vertex -101.8 -49.4 5
vertex -101.8 -48 1.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -48 1.9
vertex -63.8 -49.9 2.7
vertex -63.8 -51.2 0.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -51.2 0.8
vertex -101.8 -49.9 2.7
vertex -101.8 -48 1.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -59.7 0.8
vertex -63.8 -61 2.7
vertex -63.8 -62.8 1.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -62.8 1.9
vertex -101.8 -61 2.7
vertex -101.8 -59.7 0.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -49.8 -0.7
vertex -63.8 -48 1.9
vertex -63.8 -51.2 0.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -51.2 0.8
vertex -101.8 -48 1.9
vertex -101.8 -49.8 -0.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -59.7 0.8
vertex -63.8 -62.8 1.9
vertex -63.8 -61.1 -0.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -61.1 -0.7
vertex -101.8 -62.8 1.9
vertex -101.8 -59.7 0.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -49.8 -0.7
vertex -63.8 -51.2 0.8
vertex -63.8 -53.1 -0.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -53.1 -0.5
vertex -101.8 -51.2 0.8
vertex -101.8 -49.8 -0.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -57.7 -0.5
vertex -63.8 -59.7 0.8
vertex -63.8 -61.1 -0.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -61.1 -0.7
vertex -101.8 -59.7 0.8
vertex -101.8 -57.7 -0.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -49.8 -0.7
vertex -63.8 -53.1 -0.5
vertex -63.8 -55.4 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -55.4 -1
vertex -101.8 -53.1 -0.5
vertex -101.8 -49.8 -0.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -55.4 -1
vertex -63.8 -57.7 -0.5
vertex -63.8 -61.1 -0.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -61.1 -0.7
vertex -101.8 -57.7 -0.5
vertex -101.8 -55.4 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -52.4 -2.4
vertex -63.8 -49.8 -0.7
vertex -63.8 -55.4 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -55.4 -1
vertex -101.8 -49.8 -0.7
vertex -101.8 -52.4 -2.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -55.4 -1
vertex -63.8 -61.1 -0.7
vertex -63.8 -58.5 -2.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -58.5 -2.4
vertex -101.8 -61.1 -0.7
vertex -101.8 -55.4 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -52.4 -2.4
vertex -63.8 -55.4 -1
vertex -63.8 -58.5 -2.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -58.5 -2.4
vertex -101.8 -55.4 -1
vertex -101.8 -52.4 -2.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -63.8 -55.4 -3
vertex -63.8 -52.4 -2.4
vertex -63.8 -58.5 -2.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -101.8 -58.5 -2.4
vertex -101.8 -52.4 -2.4
vertex -101.8 -55.4 -3
endloop
endfacet
facet normal 0 0.98 0.19
outer loop
vertex -101.8 -47.4 5
vertex -101.8 -48 8.1
vertex -63.8 -48 8.1
endloop
endfacet
facet normal 0 0.98 0.19
outer loop
vertex -101.8 -47.4 5
vertex -63.8 -48 8.1
vertex -63.8 -47.4 5
endloop
endfacet
facet normal 0 0.82 0.57
outer loop
vertex -101.8 -48 8.1
vertex -101.8 -49.8 10.7
vertex -63.8 -49.8 10.7
endloop
endfacet
facet normal 0 0.82 0.57
outer loop
vertex -101.8 -48 8.1
vertex -63.8 -49.8 10.7
vertex -63.8 -48 8.1
endloop
endfacet
facet normal 0 0.55 0.84
outer loop
vertex -101.8 -49.8 10.7
vertex -101.8 -52.4 12.4
vertex -63.8 -52.4 12.4
endloop
endfacet
facet normal 0 0.55 0.84
outer loop
vertex -101.8 -49.8 10.7
vertex -63.8 -52.4 12.4
vertex -63.8 -49.8 10.7
endloop
endfacet
facet normal 0 0.2 0.98
outer loop
vertex -101.8 -52.4 12.4
vertex -101.8 -55.4 13
vertex -63.8 -55.4 13
endloop
endfacet
facet normal 0 0.2 0.98
outer loop
vertex -101.8 -52.4 12.4
vertex -63.8 -55.4 13
vertex -63.8 -52.4 12.4
endloop
endfacet
facet normal 0 -0.19 0.98
outer loop
vertex -101.8 -55.4 13
vertex -101.8 -58.5 12.4
vertex -63.8 -58.5 12.4
endloop
endfacet
facet normal 0 -0.19 0.98
outer loop
vertex -101.8 -55.4 13
vertex -63.8 -58.5 12.4
vertex -63.8 -55.4 13
endloop
endfacet
facet normal 0 -0.55 0.84
outer loop
vertex -101.8 -58.5 12.4
vertex -101.8 -61.1 10.7
vertex -63.8 -61.1 10.7
endloop
endfacet
facet normal 0 -0.55 0.84
outer loop
vertex -101.8 -58.5 12.4
vertex -63.8 -61.1 10.7
vertex -63.8 -58.5 12.4
endloop
endfacet
facet normal 0 -0.84 0.55
outer loop
vertex -101.8 -61.1 10.7
vertex -101.8 -62.8 8.1
vertex -63.8 -62.8 8.1
endloop
endfacet
facet normal 0 -0.84 0.55
outer loop
vertex -101.8 -61.1 10.7
vertex -63.8 -62.8 8.1
vertex -63.8 -61.1 10.7
endloop
endfacet
facet normal 0 -0.98 0.19
outer loop
vertex -101.8 -62.8 8.1
vertex -101.8 -63.4 5
vertex -63.8 -63.4 5
endloop
endfacet
facet normal 0 -0.98 0.19
outer loop
vertex -101.8 -62.8 8.1
vertex -63.8 -63.4 5
vertex -63.8 -62.8 8.1
endloop
endfacet
facet normal 0 -0.98 -0.19
outer loop
vertex -101.8 -63.4 5
vertex -101.8 -62.8 1.9
vertex -63.8 -62.8 1.9
endloop
endfacet
facet normal 0 -0.98 -0.19
outer loop
vertex -101.8 -63.4 5
vertex -63.8 -62.8 1.9
vertex -63.8 -63.4 5
endloop
endfacet
facet normal 0 -0.84 -0.55
outer loop
vertex -101.8 -62.8 1.9
vertex -101.8 -61.1 -0.7
vertex -63.8 -61.1 -0.7
endloop
endfacet
facet normal 0 -0.84 -0.55
outer loop
vertex -101.8 -62.8 1.9
vertex -63.8 -61.1 -0.7
vertex -63.8 -62.8 1.9
endloop
endfacet
facet normal 0 -0.55 -0.84
outer loop
vertex -101.8 -61.1 -0.7
vertex -101.8 -58.5 -2.4
vertex -63.8 -58.5 -2.4
endloop
endfacet
facet normal 0 -0.55 -0.84
outer loop
vertex -101.8 -61.1 -0.7
vertex -63.8 -58.5 -2.4
vertex -63.8 -61.1 -0.7
endloop
endfacet
facet normal 0 -0.19 -0.98
outer loop
vertex -101.8 -58.5 -2.4
vertex -101.8 -55.4 -3
vertex -63.8 -55.4 -3
endloop
endfacet
facet normal 0 -0.19 -0.98
outer loop
vertex -101.8 -58.5 -2.4
vertex -63.8 -55.4 -3
vertex -63.8 -58.5 -2.4
endloop
endfacet
facet normal 0 0.2 -0.98
outer loop
vertex -101.8 -55.4 -3
vertex -101.8 -52.4 -2.4
vertex -63.8 -52.4 -2.4
endloop
endfacet
facet normal 0 0.2 -0.98
outer loop
vertex -101.8 -55.4 -3
vertex -63.8 -52.4 -2.4
vertex -63.8 -55.4 -3
endloop
endfacet
facet normal 0 0.55 -0.84
outer loop
vertex -101.8 -52.4 -2.4
vertex -101.8 -49.8 -0.7
vertex -63.8 -49.8 -0.7
endloop
endfacet
facet normal 0 0.55 -0.84
outer loop
vertex -101.8 -52.4 -2.4
vertex -63.8 -49.8 -0.7
vertex -63.8 -52.4 -2.4
endloop
endfacet
facet normal 0 0.82 -0.57
outer loop
vertex -101.8 -49.8 -0.7
vertex -101.8 -48 1.9
vertex -63.8 -48 1.9
endloop
endfacet
facet normal 0 0.82 -0.57
outer loop
vertex -101.8 -49.8 -0.7
vertex -63.8 -48 1.9
vertex -63.8 -49.8 -0.7
endloop
endfacet
facet normal 0 0.98 -0.19
outer loop
vertex -101.8 -48 1.9
vertex -101.8 -47.4 5
vertex -63.8 -47.4 5
endloop
endfacet
facet normal 0 0.98 -0.19
outer loop
vertex -101.8 -48 1.9
vertex -63.8 -47.4 5
vertex -63.8 -48 1.9
endloop
endfacet
facet normal 0 -0.98 -0.21
outer loop
vertex -63.8 -49.4 5
vertex -63.8 -49.9 7.3
vertex -101.8 -49.9 7.3
endloop
endfacet
facet normal 0 -0.98 -0.21
outer loop
vertex -63.8 -49.4 5
vertex -101.8 -49.9 7.3
vertex -101.8 -49.4 5
endloop
endfacet
facet normal 0 -0.83 -0.56
outer loop
vertex -63.8 -49.9 7.3
vertex -63.8 -51.2 9.2
vertex -101.8 -51.2 9.2
endloop
endfacet
facet normal 0 -0.83 -0.56
outer loop
vertex -63.8 -49.9 7.3
vertex -101.8 -51.2 9.2
vertex -101.8 -49.9 7.3
endloop
endfacet
facet normal 0 -0.56 -0.83
outer loop
vertex -63.8 -51.2 9.2
vertex -63.8 -53.1 10.5
vertex -101.8 -53.1 10.5
endloop
endfacet
facet normal 0 -0.56 -0.83
outer loop
vertex -63.8 -51.2 9.2
vertex -101.8 -53.1 10.5
vertex -101.8 -51.2 9.2
endloop
endfacet
facet normal 0 -0.21 -0.98
outer loop
vertex -63.8 -53.1 10.5
vertex -63.8 -55.4 11
vertex -101.8 -55.4 11
endloop
endfacet
facet normal 0 -0.21 -0.98
outer loop
vertex -63.8 -53.1 10.5
vertex -101.8 -55.4 11
vertex -101.8 -53.1 10.5
endloop
endfacet
facet normal 0 0.21 -0.98
outer loop
vertex -63.8 -55.4 11
vertex -63.8 -57.7 10.5
vertex -101.8 -57.7 10.5
endloop
endfacet
facet normal 0 0.21 -0.98
outer loop
vertex -63.8 -55.4 11
vertex -101.8 -57.7 10.5
vertex -101.8 -55.4 11
endloop
endfacet
facet normal 0 0.54 -0.84
outer loop
vertex -63.8 -57.7 10.5
vertex -63.8 -59.7 9.2
vertex -101.8 -59.7 9.2
endloop
endfacet
facet normal 0 0.54 -0.84
outer loop
vertex -63.8 -57.7 10.5
vertex -101.8 -59.7 9.2
vertex -101.8 -57.7 10.5
endloop
endfacet
facet normal 0 0.83 -0.56
outer loop
vertex -63.8 -59.7 9.2
vertex -63.8 -61 7.3
vertex -101.8 -61 7.3
endloop
endfacet
facet normal 0 0.83 -0.56
outer loop
vertex -63.8 -59.7 9.2
vertex -101.8 -61 7.3
vertex -101.8 -59.7 9.2
endloop
endfacet
facet normal 0 0.99 -0.17
outer loop
vertex -63.8 -61 7.3
vertex -63.8 -61.4 5
vertex -101.8 -61.4 5
endloop
endfacet
facet normal 0 0.99 -0.17
outer loop
vertex -63.8 -61 7.3
vertex -101.8 -61.4 5
vertex -101.8 -61 7.3
endloop
endfacet
facet normal 0 0.99 0.17
outer loop
vertex -63.8 -61.4 5
vertex -63.8 -61 2.7
vertex -101.8 -61 2.7
endloop
endfacet
facet normal 0 0.99 0.17
outer loop
vertex -63.8 -61.4 5
vertex -101.8 -61 2.7
vertex -101.8 -61.4 5
endloop
endfacet
facet normal 0 0.83 0.56
outer loop
vertex -63.8 -61 2.7
vertex -63.8 -59.7 0.8
vertex -101.8 -59.7 0.8
endloop
endfacet
facet normal 0 0.83 0.56
outer loop
vertex -63.8 -61 2.7
vertex -101.8 -59.7 0.8
vertex -101.8 -61 2.7
endloop
endfacet
facet normal 0 0.54 0.84
outer loop
vertex -63.8 -59.7 0.8
vertex -63.8 -57.7 -0.5
vertex -101.8 -57.7 -0.5
endloop
endfacet
facet normal 0 0.54 0.84
outer loop
vertex -63.8 -59.7 0.8
vertex -101.8 -57.7 -0.5
vertex -101.8 -59.7 0.8
endloop
endfacet
facet normal 0 0.21 0.98
outer loop
vertex -63.8 -57.7 -0.5
vertex -63.8 -55.4 -1
vertex -101.8 -55.4 -1
endloop
endfacet
facet normal 0 0.21 0.98
outer loop
vertex -63.8 -57.7 -0.5
vertex -101.8 -55.4 -1
vertex -101.8 -57.7 -0.5
endloop
endfacet
facet normal 0 -0.21 0.98
outer loop
vertex -63.8 -55.4 -1
vertex -63.8 -53.1 -0.5
vertex -101.8 -53.1 -0.5
endloop
endfacet
facet normal 0 -0.21 0.98
outer loop
vertex -63.8 -55.4 -1
vertex -101.8 -53.1 -0.5
vertex -101.8 -55.4 -1
endloop
endfacet
facet normal 0 -0.56 0.83
outer loop
vertex -63.8 -53.1 -0.5
vertex -63.8 -51.2 0.8
vertex -101.8 -51.2 0.8
endloop
endfacet
facet normal 0 -0.56 0.83
outer loop
vertex -63.8 -53.1 -0.5
vertex -101.8 -51.2 0.8
vertex -101.8 -53.1 -0.5
endloop
endfacet
facet normal 0 -0.83 0.56
outer loop
vertex -63.8 -51.2 0.8
vertex -63.8 -49.9 2.7
vertex -101.8 -49.9 2.7
endloop
endfacet
facet normal 0 -0.83 0.56
outer loop
vertex -63.8 -51.2 0.8
vertex -101.8 -49.9 2.7
vertex -101.8 -51.2 0.8
endloop
endfacet
facet normal 0 -0.98 0.21
outer loop
vertex -63.8 -49.9 2.7
vertex -63.8 -49.4 5
vertex -101.8 -49.4 5
endloop
endfacet
facet normal 0 -0.98 0.21
outer loop
vertex -63.8 -49.9 2.7
vertex -101.8 -49.4 5
vertex -101.8 -49.9 2.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -49.8 14.7
vertex -64 -53.5 16.1
vertex -64 -57.4 16.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -57.4 16.1
vertex -106.5 -53.5 16.1
vertex -106.5 -49.8 14.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -49.8 14.7
vertex -64 -57.4 16.1
vertex -64 -61.1 14.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -61.1 14.7
vertex -106.5 -57.4 16.1
vertex -106.5 -49.8 14.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -46.8 12.2
vertex -64 -49.8 14.7
vertex -64 -61.1 14.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -61.1 14.7
vertex -106.5 -49.8 14.7
vertex -106.5 -46.8 12.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -46.8 12.2
vertex -64 -61.1 14.7
vertex -64 -54 12.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -54 12.9
vertex -106.5 -61.1 14.7
vertex -106.5 -46.8 12.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -54 12.9
vertex -64 -61.1 14.7
vertex -64 -56.8 12.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -56.8 12.9
vertex -106.5 -61.1 14.7
vertex -106.5 -54 12.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -56.8 12.9
vertex -64 -61.1 14.7
vertex -64 -64 12.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -64 12.2
vertex -106.5 -61.1 14.7
vertex -106.5 -56.8 12.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -46.8 12.2
vertex -64 -54 12.9
vertex -64 -51.4 11.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -51.4 11.9
vertex -106.5 -54 12.9
vertex -106.5 -46.8 12.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -59.4 11.9
vertex -64 -56.8 12.9
vertex -64 -64 12.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -64 12.2
vertex -106.5 -56.8 12.9
vertex -106.5 -59.4 11.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -44.9 8.8
vertex -64 -46.8 12.2
vertex -64 -51.4 11.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -51.4 11.9
vertex -106.5 -46.8 12.2
vertex -106.5 -44.9 8.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -59.4 11.9
vertex -64 -64 12.2
vertex -64 -66 8.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -66 8.8
vertex -106.5 -64 12.2
vertex -106.5 -59.4 11.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -44.9 8.8
vertex -64 -51.4 11.9
vertex -64 -49.3 10.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -49.3 10.2
vertex -106.5 -51.4 11.9
vertex -106.5 -44.9 8.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -61.6 10.2
vertex -64 -59.4 11.9
vertex -64 -66 8.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -66 8.8
vertex -106.5 -59.4 11.9
vertex -106.5 -61.6 10.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -44.9 8.8
vertex -64 -49.3 10.2
vertex -64 -47.9 7.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -47.9 7.7
vertex -106.5 -49.3 10.2
vertex -106.5 -44.9 8.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -63 7.7
vertex -64 -61.6 10.2
vertex -64 -66 8.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -66 8.8
vertex -106.5 -61.6 10.2
vertex -106.5 -63 7.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -44.2 5
vertex -64 -44.9 8.8
vertex -64 -47.9 7.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -47.9 7.7
vertex -106.5 -44.9 8.8
vertex -106.5 -44.2 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -63 7.7
vertex -64 -66 8.8
vertex -64 -66.7 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -66.7 5
vertex -106.5 -66 8.8
vertex -106.5 -63 7.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -44.2 5
vertex -64 -47.9 7.7
vertex -64 -47.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -47.4 5
vertex -106.5 -47.9 7.7
vertex -106.5 -44.2 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -63.5 5
vertex -64 -63 7.7
vertex -64 -66.7 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -66.7 5
vertex -106.5 -63 7.7
vertex -106.5 -63.5 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -63.5 5
vertex -64 -66.7 5
vertex -64 -66 1.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -66 1.2
vertex -106.5 -66.7 5
vertex -106.5 -63.5 5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -63 2.3
vertex -64 -63.5 5
vertex -64 -66 1.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -66 1.2
vertex -106.5 -63.5 5
vertex -106.5 -63 2.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -44.9 1.2
vertex -64 -44.2 5
vertex -64 -47.4 5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -47.4 5
vertex -106.5 -44.2 5
vertex -106.5 -44.9 1.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -44.9 1.2
vertex -64 -47.4 5
vertex -64 -47.9 2.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -47.9 2.3
vertex -106.5 -47.4 5
vertex -106.5 -44.9 1.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -44.9 1.2
vertex -64 -47.9 2.3
vertex -64 -49.3 -0.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -49.3 -0.2
vertex -106.5 -47.9 2.3
vertex -106.5 -44.9 1.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -61.6 -0.2
vertex -64 -63 2.3
vertex -64 -66 1.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -66 1.2
vertex -106.5 -63 2.3
vertex -106.5 -61.6 -0.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -46.8 -2.2
vertex -64 -44.9 1.2
vertex -64 -49.3 -0.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -49.3 -0.2
vertex -106.5 -44.9 1.2
vertex -106.5 -46.8 -2.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -61.6 -0.2
vertex -64 -66 1.2
vertex -64 -64 -2.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -64 -2.2
vertex -106.5 -66 1.2
vertex -106.5 -61.6 -0.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -46.8 -2.2
vertex -64 -49.3 -0.2
vertex -64 -51.4 -1.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -51.4 -1.9
vertex -106.5 -49.3 -0.2
vertex -106.5 -46.8 -2.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -59.4 -1.9
vertex -64 -61.6 -0.2
vertex -64 -64 -2.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -64 -2.2
vertex -106.5 -61.6 -0.2
vertex -106.5 -59.4 -1.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -46.8 -2.2
vertex -64 -51.4 -1.9
vertex -64 -54 -2.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -54 -2.9
vertex -106.5 -51.4 -1.9
vertex -106.5 -46.8 -2.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -56.8 -2.9
vertex -64 -59.4 -1.9
vertex -64 -64 -2.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -64 -2.2
vertex -106.5 -59.4 -1.9
vertex -106.5 -56.8 -2.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -49.8 -4.7
vertex -64 -46.8 -2.2
vertex -64 -54 -2.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -54 -2.9
vertex -106.5 -46.8 -2.2
vertex -106.5 -49.8 -4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -56.8 -2.9
vertex -64 -64 -2.2
vertex -64 -61.1 -4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -61.1 -4.7
vertex -106.5 -64 -2.2
vertex -106.5 -56.8 -2.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -49.8 -4.7
vertex -64 -54 -2.9
vertex -64 -56.8 -2.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -56.8 -2.9
vertex -106.5 -54 -2.9
vertex -106.5 -49.8 -4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -49.8 -4.7
vertex -64 -56.8 -2.9
vertex -64 -61.1 -4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -61.1 -4.7
vertex -106.5 -56.8 -2.9
vertex -106.5 -49.8 -4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -53.5 -6.1
vertex -64 -49.8 -4.7
vertex -64 -61.1 -4.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -61.1 -4.7
vertex -106.5 -49.8 -4.7
vertex -106.5 -53.5 -6.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -64 -53.5 -6.1
vertex -64 -61.1 -4.7
vertex -64 -57.4 -6.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.5 -57.4 -6.1
vertex -106.5 -61.1 -4.7
vertex -106.5 -53.5 -6.1
endloop
endfacet
facet normal 0 0.98 0.18
outer loop
vertex -106.5 -44.2 5
vertex -106.5 -44.9 8.8
vertex -64 -44.9 8.8
endloop
endfacet
facet normal 0 0.98 0.18
outer loop
vertex -106.5 -44.2 5
vertex -64 -44.9 8.8
vertex -64 -44.2 5
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex -106.5 -44.9 8.8
vertex -106.5 -46.8 12.2
vertex -64 -46.8 12.2
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex -106.5 -44.9 8.8
vertex -64 -46.8 12.2
vertex -64 -44.9 8.8
endloop
endfacet
facet normal 0 0.64 0.77
outer loop
vertex -106.5 -46.8 12.2
vertex -106.5 -49.8 14.7
vertex -64 -49.8 14.7
endloop
endfacet
facet normal 0 0.64 0.77
outer loop
vertex -106.5 -46.8 12.2
vertex -64 -49.8 14.7
vertex -64 -46.8 12.2
endloop
endfacet
facet normal 0 0.35 0.94
outer loop
vertex -106.5 -49.8 14.7
vertex -106.5 -53.5 16.1
vertex -64 -53.5 16.1
endloop
endfacet
facet normal 0 0.35 0.94
outer loop
vertex -106.5 -49.8 14.7
vertex -64 -53.5 16.1
vertex -64 -49.8 14.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -106.5 -53.5 16.1
vertex -106.5 -57.4 16.1
vertex -64 -57.4 16.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -106.5 -53.5 16.1
vertex -64 -57.4 16.1
vertex -64 -53.5 16.1
endloop
endfacet
facet normal 0 -0.35 0.94
outer loop
vertex -106.5 -57.4 16.1
vertex -106.5 -61.1 14.7
vertex -64 -61.1 14.7
endloop
endfacet
facet normal 0 -0.35 0.94
outer loop
vertex -106.5 -57.4 16.1
vertex -64 -61.1 14.7
vertex -64 -57.4 16.1
endloop
endfacet
facet normal 0 -0.65 0.76
outer loop
vertex -106.5 -61.1 14.7
vertex -106.5 -64 12.2
vertex -64 -64 12.2
endloop
endfacet
facet normal 0 -0.65 0.76
outer loop
vertex -106.5 -61.1 14.7
vertex -64 -64 12.2
vertex -64 -61.1 14.7
endloop
endfacet
facet normal 0 -0.86 0.51
outer loop
vertex -106.5 -64 12.2
vertex -106.5 -66 8.8
vertex -64 -66 8.8
endloop
endfacet
facet normal 0 -0.86 0.51
outer loop
vertex -106.5 -64 12.2
vertex -64 -66 8.8
vertex -64 -64 12.2
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex -106.5 -66 8.8
vertex -106.5 -66.7 5
vertex -64 -66.7 5
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex -106.5 -66 8.8
vertex -64 -66.7 5
vertex -64 -66 8.8
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex -106.5 -66.7 5
vertex -106.5 -66 1.2
vertex -64 -66 1.2
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex -106.5 -66.7 5
vertex -64 -66 1.2
vertex -64 -66.7 5
endloop
endfacet
facet normal 0 -0.86 -0.51
outer loop
vertex -106.5 -66 1.2
vertex -106.5 -64 -2.2
vertex -64 -64 -2.2
endloop
endfacet
facet normal 0 -0.86 -0.51
outer loop
vertex -106.5 -66 1.2
vertex -64 -64 -2.2
vertex -64 -66 1.2
endloop
endfacet
facet normal 0 -0.65 -0.76
outer loop
vertex -106.5 -64 -2.2
vertex -106.5 -61.1 -4.7
vertex -64 -61.1 -4.7
endloop
endfacet
facet normal 0 -0.65 -0.76
outer loop
vertex -106.5 -64 -2.2
vertex -64 -61.1 -4.7
vertex -64 -64 -2.2
endloop
endfacet
facet normal 0 -0.35 -0.94
outer loop
vertex -106.5 -61.1 -4.7
vertex -106.5 -57.4 -6.1
vertex -64 -57.4 -6.1
endloop
endfacet
facet normal 0 -0.35 -0.94
outer loop
vertex -106.5 -61.1 -4.7
vertex -64 -57.4 -6.1
vertex -64 -61.1 -4.7
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -106.5 -57.4 -6.1
vertex -106.5 -53.5 -6.1
vertex -64 -53.5 -6.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -106.5 -57.4 -6.1
vertex -64 -53.5 -6.1
vertex -64 -57.4 -6.1
endloop
endfacet
facet normal 0 0.35 -0.94
outer loop
vertex -106.5 -53.5 -6.1
vertex -106.5 -49.8 -4.7
vertex -64 -49.8 -4.7
endloop
endfacet
facet normal 0 0.35 -0.94
outer loop
vertex -106.5 -53.5 -6.1
vertex -64 -49.8 -4.7
vertex -64 -53.5 -6.1
endloop
endfacet
facet normal 0 0.64 -0.77
outer loop
vertex -106.5 -49.8 -4.7
vertex -106.5 -46.8 -2.2
vertex -64 -46.8 -2.2
endloop
endfacet
facet normal 0 0.64 -0.77
outer loop
vertex -106.5 -49.8 -4.7
vertex -64 -46.8 -2.2
vertex -64 -49.8 -4.7
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex -106.5 -46.8 -2.2
vertex -106.5 -44.9 1.2
vertex -64 -44.9 1.2
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex -106.5 -46.8 -2.2
vertex -64 -44.9 1.2
vertex -64 -46.8 -2.2
endloop
endfacet
facet normal 0 0.98 -0.18
outer loop
vertex -106.5 -44.9 1.2
vertex -106.5 -44.2 5
vertex -64 -44.2 5
endloop
endfacet
facet normal 0 0.98 -0.18
outer loop
vertex -106.5 -44.9 1.2
vertex -64 -44.2 5
vertex -64 -44.9 1.2
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex -64 -47.4 5
vertex -64 -47.9 7.7
vertex -106.5 -47.9 7.7
endloop
endfacet
facet normal 0 -0.98 -0.18
outer loop
vertex -64 -47.4 5
vertex -106.5 -47.9 7.7
vertex -106.5 -47.4 5
endloop
endfacet
facet normal 0 -0.87 -0.49
outer loop
vertex -64 -47.9 7.7
vertex -64 -49.3 10.2
vertex -106.5 -49.3 10.2
endloop
endfacet
facet normal 0 -0.87 -0.49
outer loop
vertex -64 -47.9 7.7
vertex -106.5 -49.3 10.2
vertex -106.5 -47.9 7.7
endloop
endfacet
facet normal 0 -0.63 -0.78
outer loop
vertex -64 -49.3 10.2
vertex -64 -51.4 11.9
vertex -106.5 -51.4 11.9
endloop
endfacet
facet normal 0 -0.63 -0.78
outer loop
vertex -64 -49.3 10.2
vertex -106.5 -51.4 11.9
vertex -106.5 -49.3 10.2
endloop
endfacet
facet normal 0 -0.36 -0.93
outer loop
vertex -64 -51.4 11.9
vertex -64 -54 12.9
vertex -106.5 -54 12.9
endloop
endfacet
facet normal 0 -0.36 -0.93
outer loop
vertex -64 -51.4 11.9
vertex -106.5 -54 12.9
vertex -106.5 -51.4 11.9
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -64 -54 12.9
vertex -64 -56.8 12.9
vertex -106.5 -56.8 12.9
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -64 -54 12.9
vertex -106.5 -56.8 12.9
vertex -106.5 -54 12.9
endloop
endfacet
facet normal 0 0.36 -0.93
outer loop
vertex -64 -56.8 12.9
vertex -64 -59.4 11.9
vertex -106.5 -59.4 11.9
endloop
endfacet
facet normal 0 0.36 -0.93
outer loop
vertex -64 -56.8 12.9
vertex -106.5 -59.4 11.9
vertex -106.5 -56.8 12.9
endloop
endfacet
facet normal 0 0.61 -0.79
outer loop
vertex -64 -59.4 11.9
vertex -64 -61.6 10.2
vertex -106.5 -61.6 10.2
endloop
endfacet
facet normal 0 0.61 -0.79
outer loop
vertex -64 -59.4 11.9
vertex -106.5 -61.6 10.2
vertex -106.5 -59.4 11.9
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex -64 -61.6 10.2
vertex -64 -63 7.7
vertex -106.5 -63 7.7
endloop
endfacet
facet normal 0 0.87 -0.49
outer loop
vertex -64 -61.6 10.2
vertex -106.5 -63 7.7
vertex -106.5 -61.6 10.2
endloop
endfacet
facet normal 0 0.98 -0.18
outer loop
vertex -64 -63 7.7
vertex -64 -63.5 5
vertex -106.5 -63.5 5
endloop
endfacet
facet normal 0 0.98 -0.18
outer loop
vertex -64 -63 7.7
vertex -106.5 -63.5 5
vertex -106.5 -63 7.7
endloop
endfacet
facet normal 0 0.98 0.18
outer loop
vertex -64 -63.5 5
vertex -64 -63 2.3
vertex -106.5 -63 2.3
endloop
endfacet
facet normal 0 0.98 0.18
outer loop
vertex -64 -63.5 5
vertex -106.5 -63 2.3
vertex -106.5 -63.5 5
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex -64 -63 2.3
vertex -64 -61.6 -0.2
vertex -106.5 -61.6 -0.2
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex -64 -63 2.3
vertex -106.5 -61.6 -0.2
vertex -106.5 -63 2.3
endloop
endfacet
facet normal 0 0.61 0.79
outer loop
vertex -64 -61.6 -0.2
vertex -64 -59.4 -1.9
vertex -106.5 -59.4 -1.9
endloop
endfacet
facet normal 0 0.61 0.79
outer loop
vertex -64 -61.6 -0.2
vertex -106.5 -59.4 -1.9
vertex -106.5 -61.6 -0.2
endloop
endfacet
facet normal 0 0.36 0.93
outer loop
vertex -64 -59.4 -1.9
vertex -64 -56.8 -2.9
vertex -106.5 -56.8 -2.9
endloop
endfacet
facet normal 0 0.36 0.93
outer loop
vertex -64 -59.4 -1.9
vertex -106.5 -56.8 -2.9
vertex -106.5 -59.4 -1.9
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -64 -56.8 -2.9
vertex -64 -54 -2.9
vertex -106.5 -54 -2.9
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -64 -56.8 -2.9
vertex -106.5 -54 -2.9
vertex -106.5 -56.8 -2.9
endloop
endfacet
facet normal 0 -0.36 0.93
outer loop
vertex -64 -54 -2.9
vertex -64 -51.4 -1.9
vertex -106.5 -51.4 -1.9
endloop
endfacet
facet normal 0 -0.36 0.93
outer loop
vertex -64 -54 -2.9
vertex -106.5 -51.4 -1.9
vertex -106.5 -54 -2.9
endloop
endfacet
facet normal 0 -0.63 0.78
outer loop
vertex -64 -51.4 -1.9
vertex -64 -49.3 -0.2
vertex -106.5 -49.3 -0.2
endloop
endfacet
facet normal 0 -0.63 0.78
outer loop
vertex -64 -51.4 -1.9
vertex -106.5 -49.3 -0.2
vertex -106.5 -51.4 -1.9
endloop
endfacet
facet normal 0 -0.87 0.49
outer loop
vertex -64 -49.3 -0.2
vertex -64 -47.9 2.3
vertex -106.5 -47.9 2.3
endloop
endfacet
facet normal 0 -0.87 0.49
outer loop
vertex -64 -49.3 -0.2
vertex -106.5 -47.9 2.3
vertex -106.5 -49.3 -0.2
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex -64 -47.9 2.3
vertex -64 -47.4 5
vertex -106.5 -47.4 5
endloop
endfacet
facet normal 0 -0.98 0.18
outer loop
vertex -64 -47.9 2.3
vertex -106.5 -47.4 5
vertex -106.5 -47.9 2.3
endloop
endfacet
facet normal -0.74 0.67 0.05
outer loop
vertex -14.8 -29.2 8.7
vertex -17.6 -32.3 9.2
vertex -14.5 -29.3 14.2
endloop
endfacet
facet normal -0.88 0.15 0.45
outer loop
vertex -14.5 -29.3 14.2
vertex -17.6 -32.3 9.2
vertex -16.1 -34.1 12.7
endloop
endfacet
facet normal 0.87 -0.49 0.04
outer loop
vertex 13.6 -64 7.7
vertex 16 -59.5 10.6
vertex 13.5 -63.6 14.2
endloop
endfacet
facet normal 0.69 -0.67 -0.28
outer loop
vertex 13.5 -63.6 14.2
vertex 16 -59.5 10.6
vertex 16.6 -60.4 14.2
endloop
endfacet
facet normal -0.91 -0.3 -0.29
outer loop
vertex -16.9 -59.4 11
vertex -14.6 -63.8 8.4
vertex -17.6 -60.4 14.2
endloop
endfacet
facet normal -0.13 -0.88 0.45
outer loop
vertex -17.6 -60.4 14.2
vertex -14.6 -63.8 8.4
vertex -13 -62.1 12.2
endloop
endfacet
facet normal 0.86 0.09 0.51
outer loop
vertex -10.6 -47.3 13.7
vertex -9.1 -52.1 12
vertex -10.1 -42.2 12
endloop
endfacet
facet normal 0.02 0.04 -1
outer loop
vertex -8.3 -53 13.7
vertex -4.3 -52.8 13.8
vertex -3 -56.3 13.7
endloop
endfacet
facet normal 0.02 0.04 -1
outer loop
vertex -3 -56.3 13.7
vertex -4.3 -52.8 13.8
vertex 2.3 -53.5 13.9
endloop
endfacet
facet normal -0.01 0.08 -1
outer loop
vertex -3 -56.3 13.7
vertex 2.3 -53.5 13.9
vertex 3.7 -55.8 13.7
endloop
endfacet
facet normal -0.05 0.05 -1
outer loop
vertex 3.7 -55.8 13.7
vertex 2.3 -53.5 13.9
vertex 8.5 -51.2 13.7
endloop
endfacet
facet normal -0.05 0.04 -1
outer loop
vertex 8.5 -51.2 13.7
vertex 2.3 -53.5 13.9
vertex 6.5 -48.9 13.9
endloop
endfacet
facet normal -0.09 0.01 -1
outer loop
vertex 8.5 -51.2 13.7
vertex 6.5 -48.9 13.9
vertex 9.5 -44.1 13.7
endloop
endfacet
facet normal -0.07 0 -1
outer loop
vertex 9.5 -44.1 13.7
vertex 6.5 -48.9 13.9
vertex 6.6 -44.7 13.9
endloop
endfacet
facet normal -0.06 -0.04 -1
outer loop
vertex 9.5 -44.1 13.7
vertex 6.6 -44.7 13.9
vertex 3.8 -40.3 13.9
endloop
endfacet
facet normal -0.07 -0.05 -1
outer loop
vertex 9.5 -44.1 13.7
vertex 3.8 -40.3 13.9
vertex 5.1 -37.9 13.7
endloop
endfacet
facet normal -0.02 -0.07 -1
outer loop
vertex 5.1 -37.9 13.7
vertex 3.8 -40.3 13.9
vertex -2.4 -36.3 13.7
endloop
endfacet
facet normal -0.01 -0.06 -1
outer loop
vertex -2.4 -36.3 13.7
vertex 3.8 -40.3 13.9
vertex -3 -39.3 13.9
endloop
endfacet
facet normal 0.05 -0.08 -1
outer loop
vertex -2.4 -36.3 13.7
vertex -3 -39.3 13.9
vertex -9.1 -40.8 13.7
endloop
endfacet
facet normal 0.04 -0.04 -1
outer loop
vertex -9.1 -40.8 13.7
vertex -3 -39.3 13.9
vertex -7.5 -44 13.9
endloop
endfacet
facet normal 0.09 -0.02 -1
outer loop
vertex -9.1 -40.8 13.7
vertex -7.5 -44 13.9
vertex -10.6 -47.3 13.7
endloop
endfacet
facet normal 0.06 0 -1
outer loop
vertex -10.6 -47.3 13.7
vertex -7.5 -44 13.9
vertex -7.2 -49.6 13.9
endloop
endfacet
facet normal 0.08 0.03 -1
outer loop
vertex -10.6 -47.3 13.7
vertex -7.2 -49.6 13.9
vertex -8.3 -53 13.7
endloop
endfacet
facet normal 0.02 0.05 -1
outer loop
vertex -8.3 -53 13.7
vertex -7.2 -49.6 13.9
vertex -4.3 -52.8 13.8
endloop
endfacet
facet normal -0.66 -0.75 -0.05
outer loop
vertex 6.5 -57.5 14.2
vertex 11.6 -61.8 11.8
vertex 13.5 -63.6 14.2
endloop
endfacet
facet normal -0.71 -0.7 0.03
outer loop
vertex 13.5 -63.6 14.2
vertex 11.6 -61.8 11.8
vertex 13.6 -64 7.7
endloop
endfacet
facet normal 0 -0.94 -0.34
outer loop
vertex -8.8 -58.3 14.2
vertex -7.4 -57.5 12
vertex -1.5 -58.3 14.2
endloop
endfacet
facet normal 0.95 0 -0.3
outer loop
vertex 11.3 -54.8 14.2
vertex 10.6 -53.4 12
vertex 11.3 -47.4 14.2
endloop
endfacet
facet normal 0.77 -0.64 0.02
outer loop
vertex 10.5 -39.6 12
vertex 15.6 -33.5 12
vertex 10.6 -39.4 14.2
endloop
endfacet
facet normal 0.08 0.93 0.35
outer loop
vertex 6.4 -35.4 14.2
vertex -0.5 -34 12
vertex -2 -34.7 14.2
endloop
endfacet
facet normal 0.68 0.73 -0.01
outer loop
vertex -8.7 -34.7 14.2
vertex -12.6 -31.1 11.8
vertex -14.5 -29.3 14.2
endloop
endfacet
facet normal -0.75 0.66 0.03
outer loop
vertex -11.5 -53.3 12
vertex -16.9 -59.4 11
vertex -11.6 -53.5 14.2
endloop
endfacet
facet normal -0.75 0.66 0.04
outer loop
vertex -11.6 -53.5 14.2
vertex -16.9 -59.4 11
vertex -17.6 -60.4 14.2
endloop
endfacet
facet normal 0.55 -0.16 0.82
outer loop
vertex 15.6 -33.5 12
vertex 13.5 -29.3 14.2
vertex 10.6 -39.4 14.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10.6 -39.4 14.2
vertex 13.5 -29.3 14.2
vertex 6.4 -35.4 14.2
endloop
endfacet
facet normal -0.04 -0.04 1
outer loop
vertex 6.4 -35.4 14.2
vertex 3.8 -40.3 13.9
vertex 10.6 -39.4 14.2
endloop
endfacet
facet normal -0.01 -0.06 1
outer loop
vertex 3.8 -40.3 13.9
vertex 6.4 -35.4 14.2
vertex -3 -39.3 13.9
endloop
endfacet
facet normal -0.01 -0.06 1
outer loop
vertex -3 -39.3 13.9
vertex 6.4 -35.4 14.2
vertex -2 -34.7 14.2
endloop
endfacet
facet normal 0 -0.07 1
outer loop
vertex -3 -39.3 13.9
vertex -2 -34.7 14.2
vertex -8.7 -34.7 14.2
endloop
endfacet
facet normal 0.04 -0.02 1
outer loop
vertex -3 -39.3 13.9
vertex -8.7 -34.7 14.2
vertex -11.5 -39.5 14.2
endloop
endfacet
facet normal -0.19 0.11 0.98
outer loop
vertex -11.5 -39.5 14.2
vertex -8.7 -34.7 14.2
vertex -16.1 -34.1 12.7
endloop
endfacet
facet normal -0.21 -0.23 0.95
outer loop
vertex -16.1 -34.1 12.7
vertex -8.7 -34.7 14.2
vertex -14.5 -29.3 14.2
endloop
endfacet
facet normal 0.04 -0.03 1
outer loop
vertex -3 -39.3 13.9
vertex -11.5 -39.5 14.2
vertex -7.5 -44 13.9
endloop
endfacet
facet normal -0.09 -0.15 0.98
outer loop
vertex -7.5 -44 13.9
vertex -11.5 -39.5 14.2
vertex -13 -46.5 13
endloop
endfacet
facet normal -0.16 -0.01 0.99
outer loop
vertex -7.5 -44 13.9
vertex -13 -46.5 13
vertex -7.2 -49.6 13.9
endloop
endfacet
facet normal -0.07 0.15 0.99
outer loop
vertex -7.2 -49.6 13.9
vertex -13 -46.5 13
vertex -11.6 -53.5 14.2
endloop
endfacet
facet normal 0.04 0.03 1
outer loop
vertex -7.2 -49.6 13.9
vertex -11.6 -53.5 14.2
vertex -8.8 -58.3 14.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -8.8 -58.3 14.2
vertex -11.6 -53.5 14.2
vertex -17.6 -60.4 14.2
endloop
endfacet
facet normal 0.14 -0.58 0.81
outer loop
vertex -17.6 -60.4 14.2
vertex -13 -62.1 12.2
vertex -8.8 -58.3 14.2
endloop
endfacet
facet normal 0.06 0.02 1
outer loop
vertex -7.2 -49.6 13.9
vertex -8.8 -58.3 14.2
vertex -4.3 -52.8 13.8
endloop
endfacet
facet normal 0 0.07 1
outer loop
vertex -4.3 -52.8 13.8
vertex -8.8 -58.3 14.2
vertex -1.5 -58.3 14.2
endloop
endfacet
facet normal -0.01 0.07 1
outer loop
vertex -4.3 -52.8 13.8
vertex -1.5 -58.3 14.2
vertex 2.3 -53.5 13.9
endloop
endfacet
facet normal -0.01 0.07 1
outer loop
vertex 2.3 -53.5 13.9
vertex -1.5 -58.3 14.2
vertex 6.5 -57.5 14.2
endloop
endfacet
facet normal -0.03 0.05 1
outer loop
vertex 2.3 -53.5 13.9
vertex 6.5 -57.5 14.2
vertex 11.3 -54.8 14.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.3 -54.8 14.2
vertex 6.5 -57.5 14.2
vertex 16.6 -60.4 14.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.6 -60.4 14.2
vertex 6.5 -57.5 14.2
vertex 13.5 -63.6 14.2
endloop
endfacet
facet normal -0.03 0 1
outer loop
vertex 2.3 -53.5 13.9
vertex 11.3 -54.8 14.2
vertex 11.3 -47.4 14.2
endloop
endfacet
facet normal -0.09 0.08 0.99
outer loop
vertex 2.3 -53.5 13.9
vertex 11.3 -47.4 14.2
vertex 6.5 -48.9 13.9
endloop
endfacet
facet normal -0.06 0 1
outer loop
vertex 6.5 -48.9 13.9
vertex 11.3 -47.4 14.2
vertex 6.6 -44.7 13.9
endloop
endfacet
facet normal -0.07 -0.01 1
outer loop
vertex 6.6 -44.7 13.9
vertex 11.3 -47.4 14.2
vertex 10.6 -39.4 14.2
endloop
endfacet
facet normal -0.04 -0.03 1
outer loop
vertex 6.6 -44.7 13.9
vertex 10.6 -39.4 14.2
vertex 3.8 -40.3 13.9
endloop
endfacet
facet normal 0.99 0.09 -0.05
outer loop
vertex 10.6 -39.4 14.2
vertex 11.3 -47.4 14.2
vertex 10.5 -39.6 12
endloop
endfacet
facet normal 0.91 0.2 0.37
outer loop
vertex 10.5 -39.6 12
vertex 11.3 -47.4 14.2
vertex 12 -46.5 12
endloop
endfacet
facet normal 0.1 -0.99 -0.01
outer loop
vertex 6.5 -57.5 14.2
vertex -1.5 -58.3 14.2
vertex 6.3 -57.5 12
endloop
endfacet
facet normal 0.2 -0.9 0.38
outer loop
vertex 6.3 -57.5 12
vertex -1.5 -58.3 14.2
vertex -0.5 -59 12
endloop
endfacet
facet normal -0.39 0.05 -0.92
outer loop
vertex -10.1 -42.2 12
vertex -11.5 -53.3 12
vertex -13 -46.5 13
endloop
endfacet
facet normal 0.9 0.44 0.02
outer loop
vertex 15.6 -33.5 12
vertex 13.6 -29.3 9.2
vertex 13.5 -29.3 14.2
endloop
endfacet
facet normal -0.65 0.76 -0.08
outer loop
vertex 11.7 -31.1 11.8
vertex 6.4 -35.4 14.2
vertex 13.5 -29.3 14.2
endloop
endfacet
facet normal 0.76 0.63 0.16
outer loop
vertex 10.6 -53.4 12
vertex 11.3 -54.8 14.2
vertex 16 -59.5 10.6
endloop
endfacet
facet normal 0.73 0.69 0.05
outer loop
vertex 16 -59.5 10.6
vertex 11.3 -54.8 14.2
vertex 16.6 -60.4 14.2
endloop
endfacet
facet normal -0.91 -0.39 -0.13
outer loop
vertex 5.1 -46.3 11
vertex 4.8 -48.7 20
vertex 1.7 -41.4 20
endloop
endfacet
facet normal -0.66 -0.74 0.15
outer loop
vertex 5.1 -46.3 11
vertex 1.7 -41.4 20
vertex -1.1 -40.8 11
endloop
endfacet
facet normal 0.34 -0.92 -0.17
outer loop
vertex -1.1 -40.8 11
vertex 1.7 -41.4 20
vertex -5.8 -44.2 20
endloop
endfacet
facet normal 0.82 -0.51 0.24
outer loop
vertex -1.1 -40.8 11
vertex -5.8 -44.2 20
vertex -5.9 -48.5 11
endloop
endfacet
facet normal 0.9 0.38 -0.19
outer loop
vertex -5.9 -48.5 11
vertex -5.8 -44.2 20
vertex -2.7 -51.5 20
endloop
endfacet
facet normal 0.4 0.9 0.16
outer loop
vertex -5.9 -48.5 11
vertex -2.7 -51.5 20
vertex 1 -51.6 11
endloop
endfacet
facet normal -0.35 0.93 -0.15
outer loop
vertex 1 -51.6 11
vertex -2.7 -51.5 20
vertex 4.8 -48.7 20
endloop
endfacet
facet normal -0.78 0.61 0.14
outer loop
vertex 1 -51.6 11
vertex 4.8 -48.7 20
vertex 5.1 -46.3 11
endloop
endfacet
facet normal 0.99 -0.08 -0.11
outer loop
vertex 6.9 -46.3 20
vertex 5.6 -51 12
vertex 6.2 -43.5 12
endloop
endfacet
facet normal 0.87 0.48 0.09
outer loop
vertex 6.9 -46.3 20
vertex 6.2 -43.5 12
vertex 3.5 -40.2 20
endloop
endfacet
facet normal 0.66 0.75 -0.09
outer loop
vertex 3.5 -40.2 20
vertex 6.2 -43.5 12
vertex 1.4 -39.3 12
endloop
endfacet
facet normal 0.04 0.99 0.1
outer loop
vertex 3.5 -40.2 20
vertex 1.4 -39.3 12
vertex -4.2 -39.9 20
endloop
endfacet
facet normal -0.21 0.97 -0.07
outer loop
vertex -4.2 -39.9 20
vertex 1.4 -39.3 12
vertex -5.1 -40.7 12
endloop
endfacet
facet normal -0.92 0.38 0.07
outer loop
vertex -4.2 -39.9 20
vertex -5.1 -40.7 12
vertex -7.9 -48.8 20
endloop
endfacet
facet normal -0.94 0.35 0.03
outer loop
vertex -7.9 -48.8 20
vertex -5.1 -40.7 12
vertex -7.9 -48.2 12
endloop
endfacet
facet normal -0.67 -0.74 -0.06
outer loop
vertex -7.9 -48.8 20
vertex -7.9 -48.2 12
vertex -1.9 -53.7 12
endloop
endfacet
facet normal -0.46 -0.87 0.18
outer loop
vertex -7.9 -48.8 20
vertex -1.9 -53.7 12
vertex 1.8 -54 20
endloop
endfacet
facet normal 0.33 -0.92 -0.19
outer loop
vertex 1.8 -54 20
vertex -1.9 -53.7 12
vertex 5.6 -51 12
endloop
endfacet
facet normal 0.82 -0.54 0.19
outer loop
vertex 1.8 -54 20
vertex 5.6 -51 12
vertex 6.9 -46.3 20
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.9 -46.3 20
vertex 4.8 -48.7 20
vertex 1.8 -54 20
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.8 -54 20
vertex 4.8 -48.7 20
vertex -2.7 -51.5 20
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.8 -54 20
vertex -2.7 -51.5 20
vertex -7.9 -48.8 20
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -7.9 -48.8 20
vertex -2.7 -51.5 20
vertex -5.8 -44.2 20
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -7.9 -48.8 20
vertex -5.8 -44.2 20
vertex -4.2 -39.9 20
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -4.2 -39.9 20
vertex -5.8 -44.2 20
vertex 1.7 -41.4 20
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -4.2 -39.9 20
vertex 1.7 -41.4 20
vertex 3.5 -40.2 20
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 3.5 -40.2 20
vertex 1.7 -41.4 20
vertex 6.9 -46.3 20
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.9 -46.3 20
vertex 1.7 -41.4 20
vertex 4.8 -48.7 20
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 3 -42.9 26.5
vertex -0.5 -41.5 26.5
vertex -4 -42.9 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.5 -46.5 26.5
vertex 3 -42.9 26.5
vertex -4 -42.9 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.5 -46.5 26.5
vertex -4 -42.9 26.5
vertex -5.5 -46.5 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 3 -50 26.5
vertex 4.5 -46.5 26.5
vertex -5.5 -46.5 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 3 -50 26.5
vertex -5.5 -46.5 26.5
vertex -4 -50 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.5 -51.5 26.5
vertex 3 -50 26.5
vertex -4 -50 26.5
endloop
endfacet
facet normal 0.92 0.38 0
outer loop
vertex 4.5 -46.5 12
vertex 3 -42.9 12
vertex 3 -42.9 26.5
endloop
endfacet
facet normal 0.92 0.38 0
outer loop
vertex 4.5 -46.5 12
vertex 3 -42.9 26.5
vertex 4.5 -46.5 26.5
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex 3 -42.9 12
vertex -0.5 -41.5 12
vertex -0.5 -41.5 26.5
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex 3 -42.9 12
vertex -0.5 -41.5 26.5
vertex 3 -42.9 26.5
endloop
endfacet
facet normal -0.37 0.93 0
outer loop
vertex -0.5 -41.5 12
vertex -4 -42.9 12
vertex -4 -42.9 26.5
endloop
endfacet
facet normal -0.37 0.93 0
outer loop
vertex -0.5 -41.5 12
vertex -4 -42.9 26.5
vertex -0.5 -41.5 26.5
endloop
endfacet
facet normal -0.92 0.38 0
outer loop
vertex -4 -42.9 12
vertex -5.5 -46.5 12
vertex -5.5 -46.5 26.5
endloop
endfacet
facet normal -0.92 0.38 0
outer loop
vertex -4 -42.9 12
vertex -5.5 -46.5 26.5
vertex -4 -42.9 26.5
endloop
endfacet
facet normal -0.92 -0.39 0
outer loop
vertex -5.5 -46.5 12
vertex -4 -50 12
vertex -4 -50 26.5
endloop
endfacet
facet normal -0.92 -0.39 0
outer loop
vertex -5.5 -46.5 12
vertex -4 -50 26.5
vertex -5.5 -46.5 26.5
endloop
endfacet
facet normal -0.39 -0.92 0
outer loop
vertex -4 -50 12
vertex -0.5 -51.5 12
vertex -0.5 -51.5 26.5
endloop
endfacet
facet normal -0.39 -0.92 0
outer loop
vertex -4 -50 12
vertex -0.5 -51.5 26.5
vertex -4 -50 26.5
endloop
endfacet
facet normal 0.39 -0.92 0
outer loop
vertex -0.5 -51.5 12
vertex 3 -50 12
vertex 3 -50 26.5
endloop
endfacet
facet normal 0.39 -0.92 0
outer loop
vertex -0.5 -51.5 12
vertex 3 -50 26.5
vertex -0.5 -51.5 26.5
endloop
endfacet
facet normal 0.92 -0.39 0
outer loop
vertex 3 -50 12
vertex 4.5 -46.5 12
vertex 4.5 -46.5 26.5
endloop
endfacet
facet normal 0.92 -0.39 0
outer loop
vertex 3 -50 12
vertex 4.5 -46.5 26.5
vertex 3 -50 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.8 -43.1 28.2
vertex -0.5 -41.8 28.2
vertex -3.8 -43.1 28.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -3.8 -43.1 26.5
vertex -0.5 -41.8 26.5
vertex 2.8 -43.1 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.2 -46.5 28.2
vertex 2.8 -43.1 28.2
vertex -3.8 -43.1 28.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -3.8 -43.1 26.5
vertex 2.8 -43.1 26.5
vertex 4.2 -46.5 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.2 -46.5 28.2
vertex -3.8 -43.1 28.2
vertex -5.2 -46.5 28.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -5.2 -46.5 26.5
vertex -3.8 -43.1 26.5
vertex 4.2 -46.5 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.8 -49.8 28.2
vertex 4.2 -46.5 28.2
vertex -5.2 -46.5 28.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -5.2 -46.5 26.5
vertex 4.2 -46.5 26.5
vertex 2.8 -49.8 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.8 -49.8 28.2
vertex -5.2 -46.5 28.2
vertex -3.8 -49.8 28.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -3.8 -49.8 26.5
vertex -5.2 -46.5 26.5
vertex 2.8 -49.8 26.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.5 -51.1 28.2
vertex 2.8 -49.8 28.2
vertex -3.8 -49.8 28.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -3.8 -49.8 26.5
vertex 2.8 -49.8 26.5
vertex -0.5 -51.1 26.5
endloop
endfacet
facet normal 0.92 0.38 0
outer loop
vertex 4.2 -46.5 26.5
vertex 2.8 -43.1 26.5
vertex 2.8 -43.1 28.2
endloop
endfacet
facet normal 0.92 0.38 0
outer loop
vertex 4.2 -46.5 26.5
vertex 2.8 -43.1 28.2
vertex 4.2 -46.5 28.2
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex 2.8 -43.1 26.5
vertex -0.5 -41.8 26.5
vertex -0.5 -41.8 28.2
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex 2.8 -43.1 26.5
vertex -0.5 -41.8 28.2
vertex 2.8 -43.1 28.2
endloop
endfacet
facet normal -0.37 0.93 0
outer loop
vertex -0.5 -41.8 26.5
vertex -3.8 -43.1 26.5
vertex -3.8 -43.1 28.2
endloop
endfacet
facet normal -0.37 0.93 0
outer loop
vertex -0.5 -41.8 26.5
vertex -3.8 -43.1 28.2
vertex -0.5 -41.8 28.2
endloop
endfacet
facet normal -0.92 0.38 0
outer loop
vertex -3.8 -43.1 26.5
vertex -5.2 -46.5 26.5
vertex -5.2 -46.5 28.2
endloop
endfacet
facet normal -0.92 0.38 0
outer loop
vertex -3.8 -43.1 26.5
vertex -5.2 -46.5 28.2
vertex -3.8 -43.1 28.2
endloop
endfacet
facet normal -0.92 -0.39 0
outer loop
vertex -5.2 -46.5 26.5
vertex -3.8 -49.8 26.5
vertex -3.8 -49.8 28.2
endloop
endfacet
facet normal -0.92 -0.39 0
outer loop
vertex -5.2 -46.5 26.5
vertex -3.8 -49.8 28.2
vertex -5.2 -46.5 28.2
endloop
endfacet
facet normal -0.37 -0.93 0
outer loop
vertex -3.8 -49.8 26.5
vertex -0.5 -51.1 26.5
vertex -0.5 -51.1 28.2
endloop
endfacet
facet normal -0.37 -0.93 0
outer loop
vertex -3.8 -49.8 26.5
vertex -0.5 -51.1 28.2
vertex -3.8 -49.8 28.2
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex -0.5 -51.1 26.5
vertex 2.8 -49.8 26.5
vertex 2.8 -49.8 28.2
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex -0.5 -51.1 26.5
vertex 2.8 -49.8 28.2
vertex -0.5 -51.1 28.2
endloop
endfacet
facet normal 0.92 -0.39 0
outer loop
vertex 2.8 -49.8 26.5
vertex 4.2 -46.5 26.5
vertex 4.2 -46.5 28.2
endloop
endfacet
facet normal 0.92 -0.39 0
outer loop
vertex 2.8 -49.8 26.5
vertex 4.2 -46.5 28.2
vertex 2.8 -49.8 28.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -28 -100 0.4
vertex -28 -100 13.4
vertex -28 -71 13.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -28 -100 0.4
vertex -28 -71 13.4
vertex -28 -71 0.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -28 -71 0.4
vertex -28 -71 13.4
vertex 22 -71 13.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -28 -71 0.4
vertex 22 -71 13.4
vertex 22 -71 0.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 22 -71 0.4
vertex 22 -71 13.4
vertex 22 -100 13.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 22 -71 0.4
vertex 22 -100 13.4
vertex 22 -100 0.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 22 -100 0.4
vertex 22 -100 13.4
vertex -28 -100 13.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 22 -100 0.4
vertex -28 -100 13.4
vertex -28 -100 0.4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28 -71 0.4
vertex 22 -71 0.4
vertex 22 -100 0.4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28 -71 0.4
vertex 22 -100 0.4
vertex -28 -100 0.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 22 -71 13.4
vertex -28 -71 13.4
vertex -28 -100 13.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 22 -71 13.4
vertex -28 -100 13.4
vertex 22 -100 13.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -25.2 -100 0.3
vertex -25.2 -100 13.5
vertex -25.2 -71 13.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -25.2 -100 0.3
vertex -25.2 -71 13.5
vertex -25.2 -71 0.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -25.2 -71 0.3
vertex -25.2 -71 13.5
vertex 19.2 -71 13.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -25.2 -71 0.3
vertex 19.2 -71 13.5
vertex 19.2 -71 0.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 19.2 -71 0.3
vertex 19.2 -71 13.5
vertex 19.2 -100 13.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 19.2 -71 0.3
vertex 19.2 -100 13.5
vertex 19.2 -100 0.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 19.2 -100 0.3
vertex 19.2 -100 13.5
vertex -25.2 -100 13.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 19.2 -100 0.3
vertex -25.2 -100 13.5
vertex -25.2 -100 0.3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -25.2 -71 0.3
vertex 19.2 -71 0.3
vertex 19.2 -100 0.3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -25.2 -71 0.3
vertex 19.2 -100 0.3
vertex -25.2 -100 0.3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19.2 -71 13.5
vertex -25.2 -71 13.5
vertex -25.2 -100 13.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19.2 -71 13.5
vertex -25.2 -100 13.5
vertex 19.2 -100 13.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.9 -83.7 13.7
vertex -20.2 -82.3 13.7
vertex -20.9 -83 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.9 -83.7 13.7
vertex -20.9 -83 13.7
vertex -19.6 -84.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -20 -82.4 13.7
vertex -22.4 -82.4 13.7
vertex -22.4 -83.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -20 -82.4 13.7
vertex -22.4 -83.4 13.7
vertex -20 -83.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -22.2 -82.3 13.7
vertex -23.5 -83.7 13.7
vertex -22.8 -84.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -22.2 -82.3 13.7
vertex -22.8 -84.3 13.7
vertex -21.5 -83 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.4 -83.5 13.7
vertex -23.4 -84.9 13.7
vertex -22.5 -84.9 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.4 -83.5 13.7
vertex -22.5 -84.9 13.7
vertex -22.5 -83.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.5 -84.8 13.7
vertex -22.1 -86 13.7
vertex -21.5 -85.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.5 -84.8 13.7
vertex -21.5 -85.3 13.7
vertex -22.9 -84.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -22.4 -85.9 13.7
vertex -20 -85.9 13.7
vertex -20 -84.9 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -22.4 -85.9 13.7
vertex -20 -84.9 13.7
vertex -22.4 -84.9 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -20.9 -85.5 13.7
vertex -19.6 -86.8 13.7
vertex -18.9 -86.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -20.9 -85.5 13.7
vertex -18.9 -86.2 13.7
vertex -20.2 -84.9 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.9 -86 13.7
vertex -19.9 -87.5 13.7
vertex -19 -87.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.9 -86 13.7
vertex -19 -87.5 13.7
vertex -19 -86 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.6 -86.7 13.7
vertex -20.9 -88 13.7
vertex -20.2 -88.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.6 -86.7 13.7
vertex -20.2 -88.7 13.7
vertex -18.9 -87.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -20 -87.6 13.7
vertex -22.4 -87.6 13.7
vertex -22.4 -88.6 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -20 -87.6 13.7
vertex -22.4 -88.6 13.7
vertex -20 -88.6 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -21.5 -88 13.7
vertex -22.8 -86.7 13.7
vertex -23.5 -87.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -21.5 -88 13.7
vertex -23.5 -87.3 13.7
vertex -22.2 -88.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13.9 -85.2 13.7
vertex -15.1 -84.1 13.7
vertex -15.8 -84.8 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13.9 -85.2 13.7
vertex -15.8 -84.8 13.7
vertex -14.5 -85.9 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14.9 -84.2 13.7
vertex -17.1 -84.2 13.7
vertex -17.1 -85.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14.9 -84.2 13.7
vertex -17.1 -85.1 13.7
vertex -14.9 -85.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -16.9 -84.1 13.7
vertex -18.1 -85.4 13.7
vertex -17.4 -86.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -16.9 -84.1 13.7
vertex -17.4 -86.1 13.7
vertex -16.2 -84.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18 -85.2 13.7
vertex -18 -87.5 13.7
vertex -17.1 -87.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18 -85.2 13.7
vertex -17.1 -87.5 13.7
vertex -17.1 -85.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.1 -87.3 13.7
vertex -16.9 -88.7 13.7
vertex -16.2 -88 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.1 -87.3 13.7
vertex -16.2 -88 13.7
vertex -17.4 -86.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.1 -88.6 13.7
vertex -14.9 -88.6 13.7
vertex -14.9 -87.6 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.1 -88.6 13.7
vertex -14.9 -87.6 13.7
vertex -17.1 -87.6 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.1 -88.7 13.7
vertex -13.9 -87.6 13.7
vertex -14.5 -86.8 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.1 -88.7 13.7
vertex -14.5 -86.8 13.7
vertex -15.8 -88 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -11 -88 13.7
vertex -12.2 -86.7 13.7
vertex -12.9 -87.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -11 -88 13.7
vertex -12.9 -87.3 13.7
vertex -11.7 -88.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -11.9 -87.5 13.7
vertex -11.9 -85.2 13.7
vertex -12.8 -85.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -11.9 -87.5 13.7
vertex -12.8 -85.2 13.7
vertex -12.8 -87.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12.2 -86.1 13.7
vertex -11 -84.7 13.7
vertex -11.7 -84.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12.2 -86.1 13.7
vertex -11.7 -84.1 13.7
vertex -12.9 -85.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -11.9 -85.1 13.7
vertex -9.7 -85.1 13.7
vertex -9.7 -84.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -11.9 -85.1 13.7
vertex -9.7 -84.2 13.7
vertex -11.9 -84.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -10.6 -84.7 13.7
vertex -9.4 -86.1 13.7
vertex -8.7 -85.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -10.6 -84.7 13.7
vertex -8.7 -85.4 13.7
vertex -9.9 -84.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -9.7 -85.2 13.7
vertex -9.7 -87.5 13.7
vertex -8.8 -87.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -9.7 -85.2 13.7
vertex -8.8 -87.5 13.7
vertex -8.8 -85.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -9.4 -86.7 13.7
vertex -10.6 -88 13.7
vertex -9.9 -88.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -9.4 -86.7 13.7
vertex -9.9 -88.7 13.7
vertex -8.7 -87.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -9.7 -87.6 13.7
vertex -11.9 -87.6 13.7
vertex -11.9 -88.6 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -9.7 -87.6 13.7
vertex -11.9 -88.6 13.7
vertex -9.7 -88.6 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -6.3 -88.4 13.7
vertex -6.3 -84.3 13.7
vertex -7.3 -84.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -6.3 -88.4 13.7
vertex -7.3 -84.3 13.7
vertex -7.3 -88.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -6.7 -86.4 13.7
vertex -5 -84.7 13.7
vertex -5.7 -84.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -6.7 -86.4 13.7
vertex -5.7 -84.1 13.7
vertex -7.4 -85.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -5.9 -85.1 13.7
vertex -4.1 -85.1 13.7
vertex -4.1 -84.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -5.9 -85.1 13.7
vertex -4.1 -84.2 13.7
vertex -5.9 -84.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1.5 -89.5 13.7
vertex -1.5 -84.3 13.7
vertex -2.4 -84.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1.5 -89.5 13.7
vertex -2.4 -84.3 13.7
vertex -2.4 -89.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.3 -85.1 13.7
vertex 0.6 -85.1 13.7
vertex 0.6 -84.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.3 -85.1 13.7
vertex 0.6 -84.2 13.7
vertex -2.3 -84.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.3 -84.7 13.7
vertex 1 -86.1 13.7
vertex 1.7 -85.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.3 -84.7 13.7
vertex 1.7 -85.4 13.7
vertex 0.4 -84.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.7 -85.2 13.7
vertex 0.7 -87.5 13.7
vertex 1.6 -87.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.7 -85.2 13.7
vertex 1.6 -87.5 13.7
vertex 1.6 -85.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1 -86.7 13.7
vertex -0.3 -88 13.7
vertex 0.4 -88.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1 -86.7 13.7
vertex 0.4 -88.7 13.7
vertex 1.7 -87.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.6 -87.6 13.7
vertex -2.3 -87.6 13.7
vertex -2.3 -88.6 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.6 -87.6 13.7
vertex -2.3 -88.6 13.7
vertex 0.6 -88.6 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.3 -88.4 13.7
vertex 5.3 -84.3 13.7
vertex 4.3 -84.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.3 -88.4 13.7
vertex 4.3 -84.3 13.7
vertex 4.3 -88.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.3 -83.5 13.7
vertex 5.3 -82.7 13.7
vertex 4.3 -82.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.3 -83.5 13.7
vertex 4.3 -82.7 13.7
vertex 4.3 -83.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 9.8 -88 13.7
vertex 8.6 -86.7 13.7
vertex 7.9 -87.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 9.8 -88 13.7
vertex 7.9 -87.3 13.7
vertex 9.1 -88.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8.9 -87.5 13.7
vertex 8.9 -85.2 13.7
vertex 8 -85.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8.9 -87.5 13.7
vertex 8 -85.2 13.7
vertex 8 -87.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8.6 -86.1 13.7
vertex 9.8 -84.7 13.7
vertex 9.1 -84.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8.6 -86.1 13.7
vertex 9.1 -84.1 13.7
vertex 7.9 -85.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8.9 -85.1 13.7
vertex 11.1 -85.1 13.7
vertex 11.1 -84.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8.9 -85.1 13.7
vertex 11.1 -84.2 13.7
vertex 8.9 -84.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10.2 -84.7 13.7
vertex 11.4 -86.1 13.7
vertex 12.1 -85.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10.2 -84.7 13.7
vertex 12.1 -85.4 13.7
vertex 10.9 -84.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.1 -85.2 13.7
vertex 11.1 -87.5 13.7
vertex 12 -87.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.1 -85.2 13.7
vertex 12 -87.5 13.7
vertex 12 -85.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.4 -86.7 13.7
vertex 10.2 -88 13.7
vertex 10.9 -88.7 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.4 -86.7 13.7
vertex 10.9 -88.7 13.7
vertex 12.1 -87.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.1 -87.6 13.7
vertex 8.9 -87.6 13.7
vertex 8.9 -88.6 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.1 -87.6 13.7
vertex 8.9 -88.6 13.7
vertex 11.1 -88.6 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.1 -88.4 13.7
vertex 14.1 -84.3 13.7
vertex 13.2 -84.3 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.1 -88.4 13.7
vertex 13.2 -84.3 13.7
vertex 13.2 -88.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.7 -86.2 13.7
vertex 15.2 -84.8 13.7
vertex 14.6 -84.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.7 -86.2 13.7
vertex 14.6 -84.1 13.7
vertex 13.1 -85.5 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.4 -85.1 13.7
vertex 16.2 -85.1 13.7
vertex 16.2 -84.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.4 -85.1 13.7
vertex 16.2 -84.2 13.7
vertex 14.4 -84.2 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.3 -84.7 13.7
vertex 16.6 -86.1 13.7
vertex 17.3 -85.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.3 -84.7 13.7
vertex 17.3 -85.4 13.7
vertex 16 -84.1 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.3 -85.2 13.7
vertex 16.3 -88.4 13.7
vertex 17.2 -88.4 13.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.3 -85.2 13.7
vertex 17.2 -88.4 13.7
vertex 17.2 -85.2 13.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 28.5 -92.5 4.3
vertex 28.5 -92.5 9.7
vertex 28.5 -82.5 9.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 28.5 -92.5 4.3
vertex 28.5 -82.5 9.7
vertex 28.5 -82.5 4.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 28.5 -82.5 4.3
vertex 28.5 -82.5 9.7
vertex 40.5 -82.5 9.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 28.5 -82.5 4.3
vertex 40.5 -82.5 9.7
vertex 40.5 -82.5 4.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 40.5 -82.5 4.3
vertex 40.5 -82.5 9.7
vertex 40.5 -92.5 9.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 40.5 -82.5 4.3
vertex 40.5 -92.5 9.7
vertex 40.5 -92.5 4.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 40.5 -92.5 4.3
vertex 40.5 -92.5 9.7
vertex 28.5 -92.5 9.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 40.5 -92.5 4.3
vertex 28.5 -92.5 9.7
vertex 28.5 -92.5 4.3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.5 -82.5 4.3
vertex 40.5 -82.5 4.3
vertex 40.5 -92.5 4.3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.5 -82.5 4.3
vertex 40.5 -92.5 4.3
vertex 28.5 -92.5 4.3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 40.5 -82.5 9.7
vertex 28.5 -82.5 9.7
vertex 28.5 -92.5 9.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 40.5 -82.5 9.7
vertex 28.5 -92.5 9.7
vertex 40.5 -92.5 9.7
endloop
endfacet
facet normal 0.38 0.16 -0.91
outer loop
vertex 21.2 -84.1 9.3
vertex 21.3 -82.1 9.7
vertex 25.3 -82.6 11.3
endloop
endfacet
facet normal 0.4 0.11 -0.91
outer loop
vertex 21.2 -84.1 9.3
vertex 25.3 -82.6 11.3
vertex 24.7 -84.5 10.8
endloop
endfacet
facet normal -0.23 -0.93 0.27
outer loop
vertex 21.3 -82.1 9.7
vertex 22 -82.8 7.9
vertex 24.9 -83.1 9.3
endloop
endfacet
facet normal -0.23 -0.93 0.28
outer loop
vertex 21.3 -82.1 9.7
vertex 24.9 -83.1 9.3
vertex 25.3 -82.6 11.3
endloop
endfacet
facet normal -0.18 0.77 0.61
outer loop
vertex 22 -82.8 7.9
vertex 21.2 -84.1 9.3
vertex 24.7 -84.5 10.8
endloop
endfacet
facet normal -0.24 0.73 0.65
outer loop
vertex 22 -82.8 7.9
vertex 24.7 -84.5 10.8
vertex 24.9 -83.1 9.3
endloop
endfacet
facet normal -0.36 0.34 -0.87
outer loop
vertex 24.7 -84.5 10.8
vertex 25.3 -82.6 11.3
vertex 29.7 -84.5 8.7
endloop
endfacet
facet normal -0.36 0.39 -0.85
outer loop
vertex 24.7 -84.5 10.8
vertex 29.7 -84.5 8.7
vertex 28.7 -86.3 8.3
endloop
endfacet
facet normal -0.23 -0.93 0.28
outer loop
vertex 25.3 -82.6 11.3
vertex 24.9 -83.1 9.3
vertex 28.6 -84.7 7
endloop
endfacet
facet normal -0.24 -0.93 0.27
outer loop
vertex 25.3 -82.6 11.3
vertex 28.6 -84.7 7
vertex 29.7 -84.5 8.7
endloop
endfacet
facet normal 0.61 0.54 0.58
outer loop
vertex 24.9 -83.1 9.3
vertex 24.7 -84.5 10.8
vertex 28.7 -86.3 8.3
endloop
endfacet
facet normal 0.6 0.53 0.6
outer loop
vertex 24.9 -83.1 9.3
vertex 28.7 -86.3 8.3
vertex 28.6 -84.7 7
endloop
endfacet
facet normal 0.91 -0.13 0.4
outer loop
vertex 22 -82.8 7.9
vertex 21.3 -82.1 9.7
vertex 21.2 -84.1 9.3
endloop
endfacet
facet normal -0.81 0.34 0.48
outer loop
vertex 28.7 -86.3 8.3
vertex 29.7 -84.5 8.7
vertex 28.6 -84.7 7
endloop
endfacet
facet normal 0.32 0.33 -0.89
outer loop
vertex 21.5 -93.2 9.2
vertex 21.1 -91.2 9.8
vertex 24.8 -90.7 11.3
endloop
endfacet
facet normal 0.35 0.28 -0.89
outer loop
vertex 21.5 -93.2 9.2
vertex 24.8 -90.7 11.3
vertex 25.4 -92.7 10.9
endloop
endfacet
facet normal -0.03 -0.98 0.2
outer loop
vertex 21.1 -91.2 9.8
vertex 21.9 -91.6 7.9
vertex 24.8 -91.4 9.3
endloop
endfacet
facet normal -0.01 -0.94 0.33
outer loop
vertex 21.1 -91.2 9.8
vertex 24.8 -91.4 9.3
vertex 24.8 -90.7 11.3
endloop
endfacet
facet normal -0.37 0.64 0.67
outer loop
vertex 21.9 -91.6 7.9
vertex 21.5 -93.2 9.2
vertex 25.4 -92.7 10.9
endloop
endfacet
facet normal -0.37 0.65 0.67
outer loop
vertex 21.9 -91.6 7.9
vertex 25.4 -92.7 10.9
vertex 24.8 -91.4 9.3
endloop
endfacet
facet normal -0.53 0.01 -0.85
outer loop
vertex 25.4 -92.7 10.9
vertex 24.8 -90.7 11.3
vertex 29 -88.8 8.7
endloop
endfacet
facet normal -0.53 0.01 -0.85
outer loop
vertex 25.4 -92.7 10.9
vertex 29 -88.8 8.7
vertex 29.6 -90.8 8.3
endloop
endfacet
facet normal 0.53 -0.8 0.28
outer loop
vertex 24.8 -90.7 11.3
vertex 24.8 -91.4 9.3
vertex 28.4 -89.8 7
endloop
endfacet
facet normal 0.53 -0.8 0.28
outer loop
vertex 24.8 -90.7 11.3
vertex 28.4 -89.8 7
vertex 29 -88.8 8.7
endloop
endfacet
facet normal 0.03 0.78 0.62
outer loop
vertex 24.8 -91.4 9.3
vertex 25.4 -92.7 10.9
vertex 29.6 -90.8 8.3
endloop
endfacet
facet normal 0.02 0.8 0.6
outer loop
vertex 24.8 -91.4 9.3
vertex 29.6 -90.8 8.3
vertex 28.4 -89.8 7
endloop
endfacet
facet normal 0.92 0.07 0.37
outer loop
vertex 21.9 -91.6 7.9
vertex 21.1 -91.2 9.8
vertex 21.5 -93.2 9.2
endloop
endfacet
facet normal -0.81 -0.34 0.48
outer loop
vertex 29.6 -90.8 8.3
vertex 29 -88.8 8.7
vertex 28.4 -89.8 7
endloop
endfacet
facet normal -0.09 0.64 -0.76
outer loop
vertex 40.5 -85.8 7
vertex 39.6 -85.1 7.7
vertex 43.5 -82.5 9.4
endloop
endfacet
facet normal -0.37 0.74 -0.56
outer loop
vertex 40.5 -85.8 7
vertex 43.5 -82.5 9.4
vertex 44.8 -82 9.2
endloop
endfacet
facet normal 0.67 -0.74 -0.08
outer loop
vertex 39.6 -85.1 7.7
vertex 39.9 -84.7 6.4
vertex 43.7 -81.5 8.4
endloop
endfacet
facet normal 0.62 -0.61 -0.49
outer loop
vertex 39.6 -85.1 7.7
vertex 43.7 -81.5 8.4
vertex 43.5 -82.5 9.4
endloop
endfacet
facet normal -0.55 0.15 0.82
outer loop
vertex 39.9 -84.7 6.4
vertex 40.5 -85.8 7
vertex 44.8 -82 9.2
endloop
endfacet
facet normal -0.54 0.13 0.83
outer loop
vertex 39.9 -84.7 6.4
vertex 44.8 -82 9.2
vertex 43.7 -81.5 8.4
endloop
endfacet
facet normal -0.31 0.49 -0.82
outer loop
vertex 44.8 -82 9.2
vertex 43.5 -82.5 9.4
vertex 37.7 -78.2 14.2
endloop
endfacet
facet normal -0.34 0.44 -0.83
outer loop
vertex 44.8 -82 9.2
vertex 37.7 -78.2 14.2
vertex 38.4 -77.1 14.5
endloop
endfacet
facet normal 0.75 0.39 0.54
outer loop
vertex 43.5 -82.5 9.4
vertex 43.7 -81.5 8.4
vertex 37.9 -77.2 13.3
endloop
endfacet
facet normal 0.74 0.36 0.57
outer loop
vertex 43.5 -82.5 9.4
vertex 37.9 -77.2 13.3
vertex 37.7 -78.2 14.2
endloop
endfacet
facet normal -0.51 -0.85 0.17
outer loop
vertex 43.7 -81.5 8.4
vertex 44.8 -82 9.2
vertex 38.4 -77.1 14.5
endloop
endfacet
facet normal -0.43 -0.87 0.25
outer loop
vertex 43.7 -81.5 8.4
vertex 38.4 -77.1 14.5
vertex 37.9 -77.2 13.3
endloop
endfacet
facet normal 0.06 0.23 -0.97
outer loop
vertex 38.4 -77.1 14.5
vertex 37.7 -78.2 14.2
vertex 28.8 -75.8 14.2
endloop
endfacet
facet normal 0.07 0.27 -0.96
outer loop
vertex 38.4 -77.1 14.5
vertex 28.8 -75.8 14.2
vertex 28.9 -74.4 14.6
endloop
endfacet
facet normal 0.73 0.59 0.35
outer loop
vertex 39.9 -84.7 6.4
vertex 39.6 -85.1 7.7
vertex 40.5 -85.8 7
endloop
endfacet
facet normal -0.11 0.54 -0.83
outer loop
vertex 40.5 -90.5 7
vertex 39.6 -89.6 7.7
vertex 46.5 -85.4 9.5
endloop
endfacet
facet normal -0.35 0.71 -0.61
outer loop
vertex 40.5 -90.5 7
vertex 46.5 -85.4 9.5
vertex 47.8 -85.1 9.1
endloop
endfacet
facet normal 0.58 -0.82 0.01
outer loop
vertex 39.6 -89.6 7.7
vertex 39.9 -89.4 6.3
vertex 46.8 -84.5 8.4
endloop
endfacet
facet normal 0.55 -0.71 -0.43
outer loop
vertex 39.6 -89.6 7.7
vertex 46.8 -84.5 8.4
vertex 46.5 -85.4 9.5
endloop
endfacet
facet normal -0.46 0.29 0.84
outer loop
vertex 39.9 -89.4 6.3
vertex 40.5 -90.5 7
vertex 47.8 -85.1 9.1
endloop
endfacet
facet normal -0.44 0.26 0.86
outer loop
vertex 39.9 -89.4 6.3
vertex 47.8 -85.1 9.1
vertex 46.8 -84.5 8.4
endloop
endfacet
facet normal -0.36 0.46 -0.81
outer loop
vertex 47.8 -85.1 9.1
vertex 46.5 -85.4 9.5
vertex 39.8 -80.5 15.2
endloop
endfacet
facet normal -0.4 0.4 -0.82
outer loop
vertex 47.8 -85.1 9.1
vertex 39.8 -80.5 15.2
vertex 40.4 -79.3 15.5
endloop
endfacet
facet normal 0.74 0.41 0.54
outer loop
vertex 46.5 -85.4 9.5
vertex 46.8 -84.5 8.4
vertex 39.8 -79.6 14.3
endloop
endfacet
facet normal 0.75 0.47 0.47
outer loop
vertex 46.5 -85.4 9.5
vertex 39.8 -79.6 14.3
vertex 39.8 -80.5 15.2
endloop
endfacet
facet normal -0.56 -0.82 0.1
outer loop
vertex 46.8 -84.5 8.4
vertex 47.8 -85.1 9.1
vertex 40.4 -79.3 15.5
endloop
endfacet
facet normal -0.3 -0.88 0.37
outer loop
vertex 46.8 -84.5 8.4
vertex 40.4 -79.3 15.5
vertex 39.8 -79.6 14.3
endloop
endfacet
facet normal 0.05 0.22 -0.97
outer loop
vertex 40.4 -79.3 15.5
vertex 39.8 -80.5 15.2
vertex 29.8 -78.4 15.2
endloop
endfacet
facet normal 0.05 0.21 -0.98
outer loop
vertex 40.4 -79.3 15.5
vertex 29.8 -78.4 15.2
vertex 29.9 -77 15.5
endloop
endfacet
facet normal 0.16 0.7 0.7
outer loop
vertex 39.8 -80.5 15.2
vertex 39.8 -79.6 14.3
vertex 30.2 -77.4 14.3
endloop
endfacet
facet normal 0.13 0.63 0.76
outer loop
vertex 39.8 -80.5 15.2
vertex 30.2 -77.4 14.3
vertex 29.8 -78.4 15.2
endloop
endfacet
facet normal -0.2 -0.92 0.33
outer loop
vertex 39.8 -79.6 14.3
vertex 40.4 -79.3 15.5
vertex 29.9 -77 15.5
endloop
endfacet
facet normal -0.22 -0.94 0.26
outer loop
vertex 39.8 -79.6 14.3
vertex 29.9 -77 15.5
vertex 30.2 -77.4 14.3
endloop
endfacet
facet normal 0.71 0.1 -0.7
outer loop
vertex 29.9 -77 15.5
vertex 29.8 -78.4 15.2
vertex 25.8 -78.8 11.1
endloop
endfacet
facet normal -0.59 0.61 0.52
outer loop
vertex 29.8 -78.4 15.2
vertex 26.5 -77.7 10.6
vertex 25.8 -78.8 11.1
endloop
endfacet
facet normal 0.77 0.58 0.25
outer loop
vertex 39.9 -89.4 6.3
vertex 39.6 -89.6 7.7
vertex 40.5 -90.5 7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -11.5 -26.5 0.8
vertex -11.5 -26.5 13.8
vertex -11.5 -21.9 13.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -11.5 -26.5 0.8
vertex -11.5 -21.9 13.8
vertex -11.5 -21.9 0.8
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -11.5 -21.9 0.8
vertex -11.5 -21.9 13.8
vertex 15.5 -21.9 13.8
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -11.5 -21.9 0.8
vertex 15.5 -21.9 13.8
vertex 15.5 -21.9 0.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 15.5 -21.9 0.8
vertex 15.5 -21.9 13.8
vertex 15.5 -26.5 13.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 15.5 -21.9 0.8
vertex 15.5 -26.5 13.8
vertex 15.5 -26.5 0.8
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 15.5 -26.5 0.8
vertex 15.5 -26.5 13.8
vertex -11.5 -26.5 13.8
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 15.5 -26.5 0.8
vertex -11.5 -26.5 13.8
vertex -11.5 -26.5 0.8
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.5 -21.9 13.8
vertex -11.5 -21.9 13.8
vertex -11.5 -26.5 13.8
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.5 -21.9 13.8
vertex -11.5 -26.5 13.8
vertex 15.5 -26.5 13.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -11 -26.7 0.7
vertex -11 -26.7 14
vertex -11 -21.8 14
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -11 -26.7 0.7
vertex -11 -21.8 14
vertex -11 -21.8 0.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -11 -21.8 0.7
vertex -11 -21.8 14
vertex -6 -21.8 14
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -11 -21.8 0.7
vertex -6 -21.8 14
vertex -6 -21.8 0.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -6 -21.8 0.7
vertex -6 -21.8 14
vertex -6 -26.7 14
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -6 -21.8 0.7
vertex -6 -26.7 14
vertex -6 -26.7 0.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -6 -26.7 0.7
vertex -6 -26.7 14
vertex -11 -26.7 14
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -6 -26.7 0.7
vertex -11 -26.7 14
vertex -11 -26.7 0.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -6 -21.8 14
vertex -11 -21.8 14
vertex -11 -26.7 14
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -6 -21.8 14
vertex -11 -26.7 14
vertex -6 -26.7 14
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -47.3 -28.6 0
vertex -47.3 -28.6 2.5
vertex -47.3 -21 2.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -47.3 -28.6 0
vertex -47.3 -21 2.5
vertex -47.3 -21 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -44.8 -21 0
vertex -44.8 -21 2.5
vertex -44.8 -28.6 2.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -44.8 -21 0
vertex -44.8 -28.6 2.5
vertex -44.8 -28.6 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.8 -21 2.5
vertex -47.3 -21 2.5
vertex -47.3 -28.6 2.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.8 -21 2.5
vertex -47.3 -28.6 2.5
vertex -44.8 -28.6 2.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 45.4 -37.9 0
vertex 45.4 -37.9 8.5
vertex 45.4 -27.7 8.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 45.4 -37.9 0
vertex 45.4 -27.7 8.5
vertex 45.4 -27.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 45.4 -27.7 0
vertex 45.4 -27.7 8.5
vertex 47.9 -27.7 8.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 45.4 -27.7 0
vertex 47.9 -27.7 8.5
vertex 47.9 -27.7 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 47.9 -27.7 0
vertex 47.9 -27.7 8.5
vertex 47.9 -37.9 8.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 47.9 -27.7 0
vertex 47.9 -37.9 8.5
vertex 47.9 -37.9 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 47.9 -37.9 0
vertex 47.9 -37.9 8.5
vertex 45.4 -37.9 8.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 47.9 -37.9 0
vertex 45.4 -37.9 8.5
vertex 45.4 -37.9 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.9 -27.7 8.5
vertex 45.4 -27.7 8.5
vertex 45.4 -37.9 8.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.9 -27.7 8.5
vertex 45.4 -37.9 8.5
vertex 47.9 -37.9 8.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 56.5 -39.2 4.7
vertex 56.5 -39.2 14.9
vertex 56.5 -26.5 14.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 56.5 -39.2 4.7
vertex 56.5 -26.5 14.9
vertex 56.5 -26.5 4.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 56.5 -26.5 4.7
vertex 56.5 -26.5 14.9
vertex 57.5 -26.5 14.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 56.5 -26.5 4.7
vertex 57.5 -26.5 14.9
vertex 57.5 -26.5 4.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 57.5 -26.5 4.7
vertex 57.5 -26.5 14.9
vertex 57.5 -39.2 14.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 57.5 -26.5 4.7
vertex 57.5 -39.2 14.9
vertex 57.5 -39.2 4.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 57.5 -39.2 4.7
vertex 57.5 -39.2 14.9
vertex 56.5 -39.2 14.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 57.5 -39.2 4.7
vertex 56.5 -39.2 14.9
vertex 56.5 -39.2 4.7
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 -26.5 4.7
vertex 57.5 -26.5 4.7
vertex 57.5 -39.2 4.7
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 -26.5 4.7
vertex 57.5 -39.2 4.7
vertex 56.5 -39.2 4.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 57.5 -26.5 14.9
vertex 56.5 -26.5 14.9
vertex 56.5 -39.2 14.9
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 57.5 -26.5 14.9
vertex 56.5 -39.2 14.9
vertex 57.5 -39.2 14.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57.5 -35.3 7
vertex 57.5 -35.3 12
vertex 57.5 -30.3 12
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 57.5 -35.3 7
vertex 57.5 -30.3 12
vertex 57.5 -30.3 7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 57.5 -30.3 7
vertex 57.5 -30.3 12
vertex 59.7 -30.3 12
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 57.5 -30.3 7
vertex 59.7 -30.3 12
vertex 59.7 -30.3 7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 59.7 -30.3 7
vertex 59.7 -30.3 12
vertex 59.7 -35.3 12
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 59.7 -30.3 7
vertex 59.7 -35.3 12
vertex 59.7 -35.3 7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 59.7 -35.3 7
vertex 59.7 -35.3 12
vertex 57.5 -35.3 12
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 59.7 -35.3 7
vertex 57.5 -35.3 12
vertex 57.5 -35.3 7
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 57.5 -30.3 7
vertex 59.7 -30.3 7
vertex 59.7 -35.3 7
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 57.5 -30.3 7
vertex 59.7 -35.3 7
vertex 57.5 -35.3 7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 59.7 -30.3 12
vertex 57.5 -30.3 12
vertex 57.5 -35.3 12
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 59.7 -30.3 12
vertex 57.5 -35.3 12
vertex 59.7 -35.3 12
endloop
endfacet
facet normal 0.26 0.97 0
outer loop
vertex 36.1 5.9 -1.6
vertex 33.4 6.7 -1.6
vertex 33.4 6.7 0
endloop
endfacet
facet normal 0.26 0.97 0
outer loop
vertex 36.1 5.9 -1.6
vertex 33.4 6.7 0
vertex 36.1 5.9 0
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 38.1 3.9 -1.6
vertex 36.1 5.9 0
vertex 38.1 3.9 0
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 38.1 3.9 -1.6
vertex 36.1 5.9 -1.6
vertex 36.1 5.9 0
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 51 -20 -1.6
vertex 38.9 -7.9 -1.6
vertex 38.9 -7.9 0
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 51 -20 -1.6
vertex 38.9 -7.9 0
vertex 51 -20 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.3 -74.5 -1.6
vertex 51 -74.4 -1.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.3 -74.5 -1.6
vertex 48.1 -73.9 -1.6
vertex 51 -74.4 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 48.4 -73 -1.6
vertex 51 -74.4 -1.6
vertex 48.1 -73.9 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 46.3 -74.5 -1.6
vertex 47.3 -74.5 -1.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 48.1 -72.1 -1.6
vertex 51 -74.4 -1.6
vertex 48.4 -73 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 -73.9 -1.6
vertex 46.3 -74.5 -1.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.2 -73 -1.6
vertex 45.5 -73.9 -1.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.4 -57.6 -1.6
vertex 45.5 -72.1 -1.6
vertex 45.2 -73 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.4 -57.6 -1.6
vertex 45.2 -73 -1.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51 -20 -1.6
vertex 47.3 -71.5 -1.6
vertex 46.3 -71.5 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51 -20 -1.6
vertex 48.1 -72.1 -1.6
vertex 47.3 -71.5 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51 -20 -1.6
vertex 51 -74.4 -1.6
vertex 48.1 -72.1 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 5.6 -64 -1.6
vertex 14.4 -57.6 -1.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.7 -47.4 -1.6
vertex 46.3 -71.5 -1.6
vertex 45.5 -72.1 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.7 -47.4 -1.6
vertex 51 -20 -1.6
vertex 46.3 -71.5 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.7 -47.4 -1.6
vertex 45.5 -72.1 -1.6
vertex 14.4 -57.6 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -5.2 -64 -1.6
vertex 5.6 -64 -1.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.4 -37.1 -1.6
vertex 51 -20 -1.6
vertex 17.7 -47.4 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 38.9 -7.9 -1.6
vertex 51 -20 -1.6
vertex 14.4 -37.1 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -79.7 -1.6
vertex -14 -57.6 -1.6
vertex -5.2 -64 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -79.7 -1.6
vertex -5.2 -64 -1.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -46 -74.5 -1.6
vertex -45.2 -73.9 -1.6
vertex -45.4 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -44.9 -73 -1.6
vertex -14 -57.6 -1.6
vertex -45.4 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -44.9 -73 -1.6
vertex -45.4 -79.7 -1.6
vertex -45.2 -73.9 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47 -74.5 -1.6
vertex -46 -74.5 -1.6
vertex -45.4 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.1 1.8 -1.6
vertex 38.9 1.2 -1.6
vertex 38.9 -7.9 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.3 1.2 -1.6
vertex 29.1 1.8 -1.6
vertex 38.9 -7.9 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.2 -72.1 -1.6
vertex -14 -57.6 -1.6
vertex -44.9 -73 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.2 -72.1 -1.6
vertex -17.3 -47.4 -1.6
vertex -14 -57.6 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.4 2.7 -1.6
vertex 36.1 5.9 -1.6
vertex 38.1 3.9 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.4 2.7 -1.6
vertex 38.1 3.9 -1.6
vertex 38.9 1.2 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.4 2.7 -1.6
vertex 38.9 1.2 -1.6
vertex 29.1 1.8 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 33.4 6.7 -1.6
vertex 36.1 5.9 -1.6
vertex 29.4 2.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.3 1.2 -1.6
vertex 38.9 -7.9 -1.6
vertex 14.4 -37.1 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.3 1.2 -1.6
vertex 28.3 1.2 -1.6
vertex 38.9 -7.9 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.3 1.2 -1.6
vertex 14.4 -37.1 -1.6
vertex 5.6 -30.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -46 -71.5 -1.6
vertex -17.3 -47.4 -1.6
vertex -45.2 -72.1 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.1 3.6 -1.6
vertex 33.4 6.7 -1.6
vertex 29.4 2.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.5 1.8 -1.6
vertex 27.3 1.2 -1.6
vertex 5.6 -30.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.3 4.2 -1.6
vertex 33.4 6.7 -1.6
vertex 29.1 3.6 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -74.4 -1.6
vertex -47 -74.5 -1.6
vertex -45.4 -79.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -74.4 -1.6
vertex -47.8 -73.9 -1.6
vertex -47 -74.5 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -74.4 -1.6
vertex -48.1 -73 -1.6
vertex -47.8 -73.9 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -74.4 -1.6
vertex -47.8 -72.1 -1.6
vertex -48.1 -73 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.2 2.7 -1.6
vertex 5.6 -30.7 -1.6
vertex -5.2 -30.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.2 2.7 -1.6
vertex 26.5 1.8 -1.6
vertex 5.6 -30.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.3 4.2 -1.6
vertex 33.4 6.7 -1.6
vertex 28.3 4.2 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27 1.2 -1.6
vertex -5.2 -30.7 -1.6
vertex -14 -37.1 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27 1.2 -1.6
vertex -26.2 1.8 -1.6
vertex -5.2 -30.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -25.9 2.7 -1.6
vertex -5.2 -30.7 -1.6
vertex -26.2 1.8 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -25.9 2.7 -1.6
vertex 26.5 3.6 -1.6
vertex 26.2 2.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -25.9 2.7 -1.6
vertex 26.2 2.7 -1.6
vertex -5.2 -30.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.2 3.6 -1.6
vertex 26.5 3.6 -1.6
vertex -25.9 2.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -1.6
vertex -17.3 -47.4 -1.6
vertex -46 -71.5 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -1.6
vertex -14 -37.1 -1.6
vertex -17.3 -47.4 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -1.6
vertex -47 -71.5 -1.6
vertex -47.8 -72.1 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -1.6
vertex -46 -71.5 -1.6
vertex -47 -71.5 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -1.6
vertex -47.8 -72.1 -1.6
vertex -50.6 -74.4 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 -7.9 -1.6
vertex -27 1.2 -1.6
vertex -14 -37.1 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 -7.9 -1.6
vertex -28 1.2 -1.6
vertex -27 1.2 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 -7.9 -1.6
vertex -28.8 1.8 -1.6
vertex -28 1.2 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 -7.9 -1.6
vertex -14 -37.1 -1.6
vertex -50.6 -20 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27 4.2 -1.6
vertex 27.3 4.2 -1.6
vertex 26.5 3.6 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27 4.2 -1.6
vertex 26.5 3.6 -1.6
vertex -26.2 3.6 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 1.2 -1.6
vertex -29.1 2.7 -1.6
vertex -28.8 1.8 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 1.2 -1.6
vertex -28.8 1.8 -1.6
vertex -38.5 -7.9 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 6.7 -1.6
vertex -28.8 3.6 -1.6
vertex -29.1 2.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 6.7 -1.6
vertex -28 4.2 -1.6
vertex -28.8 3.6 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 6.7 -1.6
vertex -27 4.2 -1.6
vertex -28 4.2 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -37.8 3.9 -1.6
vertex -29.1 2.7 -1.6
vertex -38.5 1.2 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 5.9 -1.6
vertex -33 6.7 -1.6
vertex -29.1 2.7 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 5.9 -1.6
vertex -29.1 2.7 -1.6
vertex -37.8 3.9 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 6.7 -1.6
vertex 33.4 6.7 -1.6
vertex 27.3 4.2 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 6.7 -1.6
vertex 27.3 4.2 -1.6
vertex -27 4.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.3 -74.5 0
vertex 45.7 -79.7 0
vertex 51 -74.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.3 -74.5 0
vertex 51 -74.4 0
vertex 48.1 -73.9 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.4 -73 0
vertex 48.1 -73.9 0
vertex 51 -74.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 46.3 -74.5 0
vertex 45.7 -79.7 0
vertex 47.3 -74.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.1 -72.1 0
vertex 48.4 -73 0
vertex 51 -74.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.5 -73.9 0
vertex 45.7 -79.7 0
vertex 46.3 -74.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.2 -73 0
vertex 45.7 -79.7 0
vertex 45.5 -73.9 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.4 -57.6 0
vertex 45.2 -73 0
vertex 45.5 -72.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.4 -57.6 0
vertex 45.7 -79.7 0
vertex 45.2 -73 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 51 -20 0
vertex 46.3 -71.5 0
vertex 47.3 -71.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 51 -20 0
vertex 47.3 -71.5 0
vertex 48.1 -72.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 51 -20 0
vertex 48.1 -72.1 0
vertex 51 -74.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.6 -64 0
vertex 45.7 -79.7 0
vertex 14.4 -57.6 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.7 -47.4 0
vertex 45.5 -72.1 0
vertex 46.3 -71.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.7 -47.4 0
vertex 46.3 -71.5 0
vertex 51 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.7 -47.4 0
vertex 14.4 -57.6 0
vertex 45.5 -72.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -5.2 -64 0
vertex 45.7 -79.7 0
vertex 5.6 -64 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.4 -37.1 0
vertex 17.7 -47.4 0
vertex 51 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.9 -7.9 0
vertex 14.4 -37.1 0
vertex 51 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.4 -79.7 0
vertex -5.2 -64 0
vertex -14 -57.6 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.4 -79.7 0
vertex 45.7 -79.7 0
vertex -5.2 -64 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -46 -74.5 0
vertex -45.4 -79.7 0
vertex -45.2 -73.9 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.9 -73 0
vertex -45.4 -79.7 0
vertex -14 -57.6 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.9 -73 0
vertex -45.2 -73.9 0
vertex -45.4 -79.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -47 -74.5 0
vertex -45.4 -79.7 0
vertex -46 -74.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.1 1.8 0
vertex 38.9 -7.9 0
vertex 38.9 1.2 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 28.3 1.2 0
vertex 38.9 -7.9 0
vertex 29.1 1.8 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.2 -72.1 0
vertex -44.9 -73 0
vertex -14 -57.6 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.2 -72.1 0
vertex -14 -57.6 0
vertex -17.3 -47.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.4 2.7 0
vertex 38.1 3.9 0
vertex 36.1 5.9 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.4 2.7 0
vertex 38.9 1.2 0
vertex 38.1 3.9 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.4 2.7 0
vertex 29.1 1.8 0
vertex 38.9 1.2 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 33.4 6.7 0
vertex 29.4 2.7 0
vertex 36.1 5.9 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.3 1.2 0
vertex 14.4 -37.1 0
vertex 38.9 -7.9 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.3 1.2 0
vertex 38.9 -7.9 0
vertex 28.3 1.2 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.3 1.2 0
vertex 5.6 -30.7 0
vertex 14.4 -37.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -46 -71.5 0
vertex -45.2 -72.1 0
vertex -17.3 -47.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.1 3.6 0
vertex 29.4 2.7 0
vertex 33.4 6.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 26.5 1.8 0
vertex 5.6 -30.7 0
vertex 27.3 1.2 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 28.3 4.2 0
vertex 29.1 3.6 0
vertex 33.4 6.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -74.4 0
vertex -45.4 -79.7 0
vertex -47 -74.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -74.4 0
vertex -47 -74.5 0
vertex -47.8 -73.9 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -74.4 0
vertex -47.8 -73.9 0
vertex -48.1 -73 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -74.4 0
vertex -48.1 -73 0
vertex -47.8 -72.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 26.2 2.7 0
vertex -5.2 -30.7 0
vertex 5.6 -30.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 26.2 2.7 0
vertex 5.6 -30.7 0
vertex 26.5 1.8 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.3 4.2 0
vertex 28.3 4.2 0
vertex 33.4 6.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27 1.2 0
vertex -14 -37.1 0
vertex -5.2 -30.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27 1.2 0
vertex -5.2 -30.7 0
vertex -26.2 1.8 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.9 2.7 0
vertex -26.2 1.8 0
vertex -5.2 -30.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.9 2.7 0
vertex 26.2 2.7 0
vertex 26.5 3.6 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.9 2.7 0
vertex -5.2 -30.7 0
vertex 26.2 2.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -26.2 3.6 0
vertex -25.9 2.7 0
vertex 26.5 3.6 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -20 0
vertex -46 -71.5 0
vertex -17.3 -47.4 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -20 0
vertex -17.3 -47.4 0
vertex -14 -37.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -20 0
vertex -47.8 -72.1 0
vertex -47 -71.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -20 0
vertex -47 -71.5 0
vertex -46 -71.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -20 0
vertex -50.6 -74.4 0
vertex -47.8 -72.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38.5 -7.9 0
vertex -14 -37.1 0
vertex -27 1.2 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38.5 -7.9 0
vertex -27 1.2 0
vertex -28 1.2 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38.5 -7.9 0
vertex -28 1.2 0
vertex -28.8 1.8 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38.5 -7.9 0
vertex -50.6 -20 0
vertex -14 -37.1 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27 4.2 0
vertex 26.5 3.6 0
vertex 27.3 4.2 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27 4.2 0
vertex -26.2 3.6 0
vertex 26.5 3.6 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38.5 1.2 0
vertex -28.8 1.8 0
vertex -29.1 2.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38.5 1.2 0
vertex -38.5 -7.9 0
vertex -28.8 1.8 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 6.7 0
vertex -29.1 2.7 0
vertex -28.8 3.6 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 6.7 0
vertex -28.8 3.6 0
vertex -28 4.2 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 6.7 0
vertex -28 4.2 0
vertex -27 4.2 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -37.8 3.9 0
vertex -38.5 1.2 0
vertex -29.1 2.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 5.9 0
vertex -29.1 2.7 0
vertex -33 6.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 5.9 0
vertex -37.8 3.9 0
vertex -29.1 2.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 6.7 0
vertex 27.3 4.2 0
vertex 33.4 6.7 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 6.7 0
vertex -27 4.2 0
vertex 27.3 4.2 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 33.4 6.7 -1.6
vertex -33 6.7 -1.6
vertex -33 6.7 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 33.4 6.7 -1.6
vertex -33 6.7 0
vertex 33.4 6.7 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 51 -74.4 -1.6
vertex 51 -20 -1.6
vertex 51 -20 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 51 -74.4 -1.6
vertex 51 -20 0
vertex 51 -74.4 0
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -35.8 5.9 -1.6
vertex -37.8 3.9 0
vertex -35.8 5.9 0
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -35.8 5.9 -1.6
vertex -37.8 3.9 -1.6
vertex -37.8 3.9 0
endloop
endfacet
facet normal -0.26 0.97 0
outer loop
vertex -33 6.7 -1.6
vertex -35.8 5.9 0
vertex -33 6.7 0
endloop
endfacet
facet normal -0.26 0.97 0
outer loop
vertex -33 6.7 -1.6
vertex -35.8 5.9 -1.6
vertex -35.8 5.9 0
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex 45.7 -79.7 0
vertex 51 -74.4 -1.6
vertex 51 -74.4 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -45.4 -79.7 -1.6
vertex 45.7 -79.7 -1.6
vertex 45.7 -79.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -45.4 -79.7 -1.6
vertex 45.7 -79.7 0
vertex -45.4 -79.7 0
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -38.5 -7.9 -1.6
vertex -50.6 -20 -1.6
vertex -50.6 -20 0
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -38.5 -7.9 -1.6
vertex -50.6 -20 0
vertex -38.5 -7.9 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -50.6 -20 -1.6
vertex -50.6 -74.4 -1.6
vertex -50.6 -74.4 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -50.6 -20 -1.6
vertex -50.6 -74.4 0
vertex -50.6 -20 0
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex 14.4 -37.1 -1.6
vertex 17.7 -47.4 -1.6
vertex 17.7 -47.4 0
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex 14.4 -37.1 -1.6
vertex 17.7 -47.4 0
vertex 14.4 -37.1 0
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 5.6 -30.7 -1.6
vertex 14.4 -37.1 0
vertex 5.6 -30.7 0
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 5.6 -30.7 -1.6
vertex 14.4 -37.1 -1.6
vertex 14.4 -37.1 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -5.2 -30.7 -1.6
vertex 5.6 -30.7 0
vertex -5.2 -30.7 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -5.2 -30.7 -1.6
vertex 5.6 -30.7 -1.6
vertex 5.6 -30.7 0
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -14 -37.1 -1.6
vertex -5.2 -30.7 0
vertex -14 -37.1 0
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -14 -37.1 -1.6
vertex -5.2 -30.7 -1.6
vertex -5.2 -30.7 0
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -17.3 -47.4 -1.6
vertex -17.3 -47.4 0
vertex -14 -57.6 0
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -17.3 -47.4 -1.6
vertex -14 -37.1 0
vertex -17.3 -47.4 0
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -17.3 -47.4 -1.6
vertex -14 -37.1 -1.6
vertex -14 -37.1 0
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -14 -57.6 -1.6
vertex -17.3 -47.4 -1.6
vertex -14 -57.6 0
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -5.2 -64 -1.6
vertex -14 -57.6 0
vertex -5.2 -64 0
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -5.2 -64 -1.6
vertex -14 -57.6 -1.6
vertex -14 -57.6 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 5.6 -64 -1.6
vertex -5.2 -64 0
vertex 5.6 -64 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 5.6 -64 -1.6
vertex -5.2 -64 -1.6
vertex -5.2 -64 0
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex 14.4 -57.6 -1.6
vertex 5.6 -64 0
vertex 14.4 -57.6 0
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex 14.4 -57.6 -1.6
vertex 5.6 -64 -1.6
vertex 5.6 -64 0
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex 17.7 -47.4 -1.6
vertex 14.4 -57.6 0
vertex 17.7 -47.4 0
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex 17.7 -47.4 -1.6
vertex 14.4 -57.6 -1.6
vertex 14.4 -57.6 0
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 28.3 4.2 -1.6
vertex 29.1 3.6 0
vertex 28.3 4.2 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27.3 4.2 -1.6
vertex 28.3 4.2 0
vertex 27.3 4.2 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27.3 4.2 -1.6
vertex 28.3 4.2 -1.6
vertex 28.3 4.2 0
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex 26.5 3.6 -1.6
vertex 27.3 4.2 -1.6
vertex 27.3 4.2 0
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex -27 4.2 -1.6
vertex -26.2 3.6 0
vertex -27 4.2 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -28 4.2 -1.6
vertex -27 4.2 0
vertex -28 4.2 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -28 4.2 -1.6
vertex -27 4.2 -1.6
vertex -27 4.2 0
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -28.8 3.6 -1.6
vertex -28 4.2 -1.6
vertex -28 4.2 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 38.9 -7.9 -4.6
vertex 38.9 1.2 -4.6
vertex 38.9 1.2 -1.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 38.9 -7.9 -4.6
vertex 38.9 1.2 -1.6
vertex 38.9 -7.9 -1.6
endloop
endfacet
facet normal 0.26 0.97 0
outer loop
vertex 36.1 5.9 -4.6
vertex 33.4 6.7 -4.6
vertex 33.4 6.7 -1.6
endloop
endfacet
facet normal 0.26 0.97 0
outer loop
vertex 36.1 5.9 -4.6
vertex 33.4 6.7 -1.6
vertex 36.1 5.9 -1.6
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 38.1 3.9 -4.6
vertex 36.1 5.9 -1.6
vertex 38.1 3.9 -1.6
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 38.1 3.9 -4.6
vertex 36.1 5.9 -4.6
vertex 36.1 5.9 -1.6
endloop
endfacet
facet normal 0.97 0.26 0
outer loop
vertex 38.9 1.2 -4.6
vertex 38.1 3.9 -4.6
vertex 38.1 3.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.2 -76.5 -1.6
vertex 45.7 -79.7 -1.6
vertex 51 -74.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.2 -76.5 -1.6
vertex 45.2 -78.5 -1.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.2 -74 -1.6
vertex 47.2 -76.5 -1.6
vertex 51 -74.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.3 -74.6 -1.6
vertex 47.2 -76.5 -1.6
vertex 48.2 -74 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.5 -73 -1.6
vertex 48.2 -74 -1.6
vertex 51 -74.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 46.3 -74.6 -1.6
vertex 47.2 -76.5 -1.6
vertex 47.3 -74.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 46.3 -74.6 -1.6
vertex 45.2 -76.1 -1.6
vertex 47.2 -76.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.8 -71.1 -1.6
vertex 48.5 -73 -1.6
vertex 51 -74.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.2 -72 -1.6
vertex 48.5 -73 -1.6
vertex 49.8 -71.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.4 -74 -1.6
vertex 45.2 -76.1 -1.6
vertex 46.3 -74.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.7 -74.6 -1.6
vertex 45.2 -76.1 -1.6
vertex 45.4 -74 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.1 -73 -1.6
vertex 43.7 -74.6 -1.6
vertex 45.4 -74 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.1 -69.8 -1.6
vertex 47.3 -71.4 -1.6
vertex 48.2 -72 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48.1 -69.8 -1.6
vertex 48.2 -72 -1.6
vertex 49.8 -71.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.3 -72.5 -1.6
vertex 45.1 -73 -1.6
vertex 45.4 -72 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.3 -72.5 -1.6
vertex 43.7 -74.6 -1.6
vertex 45.1 -73 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 46.1 -69.6 -1.6
vertex 46.3 -71.4 -1.6
vertex 47.3 -71.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 46.1 -69.6 -1.6
vertex 47.3 -71.4 -1.6
vertex 48.1 -69.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.2 -70.6 -1.6
vertex 43.3 -72.5 -1.6
vertex 45.4 -72 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.2 -70.6 -1.6
vertex 45.4 -72 -1.6
vertex 46.3 -71.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.2 -70.6 -1.6
vertex 46.3 -71.4 -1.6
vertex 46.1 -69.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.9 -79.7 -1.6
vertex 45.7 -79.7 -1.6
vertex 45.2 -78.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1 -78.5 -1.6
vertex 23.8 -79.7 -1.6
vertex 23.8 -78.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.4 -63 -1.6
vertex 16.7 -65.1 -1.6
vertex 18.2 -63.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.6 -63.6 -1.6
vertex 16.7 -65.1 -1.6
vertex 16.4 -63 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.6 -63.6 -1.6
vertex 14.7 -65.5 -1.6
vertex 16.7 -65.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.8 -62 -1.6
vertex 16.4 -63 -1.6
vertex 18.2 -63.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.8 -62 -1.6
vertex 18.2 -63.6 -1.6
vertex 18.5 -61.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.5 -63.6 -1.6
vertex 14.7 -65.5 -1.6
vertex 15.6 -63.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.6 -78.5 -1.6
vertex 23.8 -79.7 -1.6
vertex 1 -78.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.4 -61 -1.6
vertex 16.8 -62 -1.6
vertex 18.5 -61.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.8 -64.6 -1.6
vertex 14.7 -65.5 -1.6
vertex 14.5 -63.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.7 -59.7 -1.6
vertex 16.4 -61 -1.6
vertex 18.5 -61.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.7 -63 -1.6
vertex 12.8 -64.6 -1.6
vertex 14.5 -63.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.6 -60.4 -1.6
vertex 16.4 -61 -1.6
vertex 17.7 -59.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.7 -62.9 -1.6
vertex 13.7 -63 -1.6
vertex 13.4 -62 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.7 -62.9 -1.6
vertex 12.8 -64.6 -1.6
vertex 13.7 -63 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.9 -58.6 -1.6
vertex 14.5 -60.4 -1.6
vertex 15.6 -60.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.9 -58.6 -1.6
vertex 15.6 -60.4 -1.6
vertex 17.7 -59.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.7 -60.9 -1.6
vertex 8.4 -64.8 -1.6
vertex 11.7 -62.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.7 -60.9 -1.6
vertex 13.4 -62 -1.6
vertex 13.7 -61 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.7 -60.9 -1.6
vertex 11.7 -62.9 -1.6
vertex 13.4 -62 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.9 -58.7 -1.6
vertex 14.5 -60.4 -1.6
vertex 15.9 -58.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.9 -58.7 -1.6
vertex 15.9 -58.6 -1.6
vertex 17.8 -55.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.2 -60 -1.6
vertex 11.7 -60.9 -1.6
vertex 13.7 -61 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13 -59.2 -1.6
vertex 13.7 -61 -1.6
vertex 14.5 -60.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13 -59.2 -1.6
vertex 14.5 -60.4 -1.6
vertex 13.9 -58.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13 -59.2 -1.6
vertex 12.2 -60 -1.6
vertex 13.7 -61 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 51 -20 -1.6
vertex 49.8 -71.1 -1.6
vertex 51 -74.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1 -66.6 -1.6
vertex -0.6 -78.5 -1.6
vertex 1 -78.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19.5 -48.1 -1.6
vertex 42 -48.1 -1.6
vertex 42 -46.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.9 -65.1 -1.6
vertex 1 -66.6 -1.6
vertex 4.8 -66.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.9 -65.1 -1.6
vertex 4.8 -66.1 -1.6
vertex 8.4 -64.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.9 -65.1 -1.6
vertex 8.4 -64.8 -1.6
vertex 11.7 -60.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.9 -48.8 -1.6
vertex 19 -51.8 -1.6
vertex 19.5 -48.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.9 -48.8 -1.6
vertex 17.8 -55.4 -1.6
vertex 19 -51.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.9 -48.8 -1.6
vertex 13.9 -58.7 -1.6
vertex 17.8 -55.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19.5 -46.6 -1.6
vertex 17.9 -48.8 -1.6
vertex 19.5 -48.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19.5 -46.6 -1.6
vertex 19.5 -48.1 -1.6
vertex 42 -46.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.6 -66.6 -1.6
vertex 1 -66.6 -1.6
vertex 1.9 -65.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.6 -66.6 -1.6
vertex -0.6 -78.5 -1.6
vertex 1 -66.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -4.9 -66 -1.6
vertex -0.6 -66.6 -1.6
vertex 1.9 -65.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -8.6 -62.8 -1.6
vertex -9 -64.3 -1.6
vertex -4.9 -66 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -8.6 -62.8 -1.6
vertex -4.9 -66 -1.6
vertex 1.9 -65.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.5 -38.3 -1.6
vertex 17.9 -48.8 -1.6
vertex 19.5 -46.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.5 -35.6 -1.6
vertex 15.5 -38.3 -1.6
vertex 19.5 -46.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12.6 -61.8 -1.6
vertex -9 -64.3 -1.6
vertex -8.6 -62.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14.7 -63 -1.6
vertex -14.7 -65.2 -1.6
vertex -13.1 -63.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.5 -63.6 -1.6
vertex -14.7 -65.2 -1.6
vertex -14.7 -63 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.5 -63.6 -1.6
vertex -16.8 -65.4 -1.6
vertex -14.7 -65.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14.4 -62 -1.6
vertex -14.7 -63 -1.6
vertex -13.1 -63.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14.4 -62 -1.6
vertex -13.1 -63.9 -1.6
vertex -12.6 -61.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -16.6 -63.6 -1.6
vertex -16.8 -65.4 -1.6
vertex -15.5 -63.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.9 -7.9 -1.6
vertex 49.8 -20.5 -1.6
vertex 51 -20 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14.7 -61 -1.6
vertex -14.4 -62 -1.6
vertex -12.6 -61.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.6 -8.4 -1.6
vertex 49.8 -20.5 -1.6
vertex 38.9 -7.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.6 -64.3 -1.6
vertex -16.8 -65.4 -1.6
vertex -16.6 -63.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.4 -63 -1.6
vertex -18.6 -64.3 -1.6
vertex -16.6 -63.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.5 -58.5 -1.6
vertex -14.7 -61 -1.6
vertex -12.6 -61.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.5 -58.5 -1.6
vertex -16.6 -60.4 -1.6
vertex -15.5 -60.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.5 -58.5 -1.6
vertex -15.5 -60.4 -1.6
vertex -14.7 -61 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.5 -62.4 -1.6
vertex -17.4 -63 -1.6
vertex -17.8 -62 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.5 -62.4 -1.6
vertex -18.6 -64.3 -1.6
vertex -17.4 -63 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.6 -58.9 -1.6
vertex -17.4 -61 -1.6
vertex -16.6 -60.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.6 -58.9 -1.6
vertex -16.6 -60.4 -1.6
vertex -15.5 -58.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.1 -60.3 -1.6
vertex -17.4 -61 -1.6
vertex -17.6 -58.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.1 -60.3 -1.6
vertex -17.8 -62 -1.6
vertex -17.4 -61 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.1 -60.3 -1.6
vertex -19.5 -62.4 -1.6
vertex -17.8 -62 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.9 -55 -1.6
vertex -12.6 -61.8 -1.6
vertex -8.6 -62.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.9 -55 -1.6
vertex -15.5 -58.5 -1.6
vertex -12.6 -61.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.6 -31.2 -1.6
vertex 15.5 -38.3 -1.6
vertex 15.5 -35.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.4 -55.3 -1.6
vertex -15.5 -58.5 -1.6
vertex -15.9 -55 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.6 1.2 -1.6
vertex 38.9 -7.9 -1.6
vertex 38.9 1.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.6 1.2 -1.6
vertex 37.6 -8.4 -1.6
vertex 38.9 -7.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6 -28.9 -1.6
vertex 7.6 -31.2 -1.6
vertex 15.5 -35.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.1 3.3 -1.6
vertex 38.9 1.2 -1.6
vertex 38.1 3.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.1 3.3 -1.6
vertex 37.6 1.2 -1.6
vertex 38.9 1.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.6 -51.8 -1.6
vertex -17.4 -55.3 -1.6
vertex -15.9 -55 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.1 5.9 -1.6
vertex 35.5 4.9 -1.6
vertex 37.1 3.3 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.1 5.9 -1.6
vertex 37.1 3.3 -1.6
vertex 38.1 3.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -46.9 -76.5 -1.6
vertex -45.4 -79.7 -1.6
vertex -44.9 -78.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.1 -48.2 -1.6
vertex -18.6 -51.8 -1.6
vertex -15.9 -55 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.1 -74 -1.6
vertex -44.9 -76.1 -1.6
vertex -43.4 -74.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -46 -74.6 -1.6
vertex -44.9 -76.1 -1.6
vertex -45.1 -74 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -46 -74.6 -1.6
vertex -46.9 -76.5 -1.6
vertex -44.9 -76.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.8 -73 -1.6
vertex -43.4 -74.6 -1.6
vertex -43 -72.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.8 -73 -1.6
vertex -45.1 -74 -1.6
vertex -43.4 -74.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -47 -74.6 -1.6
vertex -46.9 -76.5 -1.6
vertex -46 -74.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.2 1.7 -1.6
vertex 29.8 -0.1 -1.6
vertex 31.1 1.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 28.3 1.1 -1.6
vertex 29.8 -0.1 -1.6
vertex 29.2 1.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 28.3 1.1 -1.6
vertex 27.8 -0.8 -1.6
vertex 29.8 -0.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.3 -44.4 -1.6
vertex -19.1 -48.2 -1.6
vertex -15.9 -55 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.3 -44.4 -1.6
vertex -19.1 -46.5 -1.6
vertex -19.1 -48.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.1 -72 -1.6
vertex -44.8 -73 -1.6
vertex -43 -72.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -3 -29.8 -1.6
vertex 7.6 -31.2 -1.6
vertex 6 -28.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.5 2.7 -1.6
vertex 31.1 1.6 -1.6
vertex 31.1 3.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.5 2.7 -1.6
vertex 29.2 1.7 -1.6
vertex 31.1 1.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -43.9 -70.6 -1.6
vertex -45.1 -72 -1.6
vertex -43 -72.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 33.4 6.7 -1.6
vertex 35.5 4.9 -1.6
vertex 36.1 5.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 33.4 6.7 -1.6
vertex 33.3 5.5 -1.6
vertex 35.5 4.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.3 1.1 -1.6
vertex 27.8 -0.8 -1.6
vertex 28.3 1.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -47.9 -74 -1.6
vertex -46.9 -76.5 -1.6
vertex -47 -74.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.8 -0.1 -1.6
vertex 27.8 -0.8 -1.6
vertex 27.3 1.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.2 3.7 -1.6
vertex 29.5 2.7 -1.6
vertex 31.1 3.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -46 -71.4 -1.6
vertex -45.1 -72 -1.6
vertex -43.9 -70.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 26.4 1.7 -1.6
vertex 25.8 -0.1 -1.6
vertex 27.3 1.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.9 5.5 -1.6
vertex 33.3 5.5 -1.6
vertex 33.4 6.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.9 5.5 -1.6
vertex 29.2 3.7 -1.6
vertex 31.1 3.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 28.3 4.3 -1.6
vertex 29.2 3.7 -1.6
vertex 29.9 5.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.8 -69.6 -1.6
vertex -46 -71.4 -1.6
vertex -43.9 -70.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.8 -69.6 -1.6
vertex -47 -71.4 -1.6
vertex -46 -71.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -74.4 -1.6
vertex -46.9 -76.5 -1.6
vertex -47.9 -74 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -74.4 -1.6
vertex -47.9 -74 -1.6
vertex -48.2 -73 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -74.4 -1.6
vertex -45.4 -79.7 -1.6
vertex -46.9 -76.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -5.6 -28.9 -1.6
vertex -3 -29.8 -1.6
vertex 6 -28.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.3 4.3 -1.6
vertex 28.3 4.3 -1.6
vertex 29.9 5.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 24.5 1.6 -1.6
vertex 25.8 -0.1 -1.6
vertex 26.4 1.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 24.5 1.6 -1.6
vertex 26.4 1.7 -1.6
vertex 26.1 2.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12.5 -34.8 -1.6
vertex -3 -29.8 -1.6
vertex -5.6 -28.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -47.8 -69.8 -1.6
vertex -47 -71.4 -1.6
vertex -45.8 -69.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -47.8 -69.8 -1.6
vertex -47.9 -72 -1.6
vertex -47 -71.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -49.5 -71.1 -1.6
vertex -47.9 -72 -1.6
vertex -47.8 -69.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -49.5 -71.1 -1.6
vertex -48.2 -73 -1.6
vertex -47.9 -72 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -49.5 -71.1 -1.6
vertex -50.6 -74.4 -1.6
vertex -48.2 -73 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 24.5 3.7 -1.6
vertex 26.1 2.7 -1.6
vertex 26.4 3.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 24.5 3.7 -1.6
vertex 24.5 1.6 -1.6
vertex 26.1 2.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.1 -35.6 -1.6
vertex -19.1 -46.5 -1.6
vertex -17.3 -44.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.1 -35.6 -1.6
vertex -12.5 -34.8 -1.6
vertex -5.6 -28.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.1 -35.6 -1.6
vertex -17.3 -44.4 -1.6
vertex -12.5 -34.8 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.7 5.5 -1.6
vertex 27.3 4.3 -1.6
vertex 29.9 5.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.7 5.5 -1.6
vertex 26.4 3.7 -1.6
vertex 27.3 4.3 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.7 5.5 -1.6
vertex 29.9 5.5 -1.6
vertex 33.4 6.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.7 5.5 -1.6
vertex 24.5 3.7 -1.6
vertex 26.4 3.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.5 5.9 -1.6
vertex 25.7 5.5 -1.6
vertex 33.4 6.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42 -46.6 -1.6
vertex -19.1 -48.2 -1.6
vertex -19.1 -46.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42 -46.6 -1.6
vertex -42 -48.1 -1.6
vertex -19.1 -48.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -26.1 1.7 -1.6
vertex -25.5 -0.1 -1.6
vertex -24.2 1.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27 1.1 -1.6
vertex -25.5 -0.1 -1.6
vertex -26.1 1.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27 1.1 -1.6
vertex -27.5 -0.8 -1.6
vertex -25.5 -0.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.8 2.7 -1.6
vertex -26.1 1.7 -1.6
vertex -24.2 1.6 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.8 2.7 -1.6
vertex -24.2 1.6 -1.6
vertex -24.2 3.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28 1.1 -1.6
vertex -27.5 -0.8 -1.6
vertex -27 1.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.5 -0.1 -1.6
vertex -27.5 -0.8 -1.6
vertex -28 1.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -26.1 3.7 -1.6
vertex -25.8 2.7 -1.6
vertex -24.2 3.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.9 1.7 -1.6
vertex -29.5 -0.1 -1.6
vertex -28 1.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50.6 -20 -1.6
vertex -50.6 -74.4 -1.6
vertex -49.5 -71.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38.5 -7.9 -1.6
vertex -50.6 -20 -1.6
vertex -49.4 -20.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38.5 -7.9 -1.6
vertex -49.4 -20.5 -1.6
vertex -37.4 -8.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.4 5.5 -1.6
vertex -26.1 3.7 -1.6
vertex -24.2 3.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27 4.3 -1.6
vertex -26.1 3.7 -1.6
vertex -25.4 5.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.8 1.6 -1.6
vertex -29.5 -0.1 -1.6
vertex -28.9 1.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.8 1.6 -1.6
vertex -28.9 1.7 -1.6
vertex -29.2 2.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.8 3.7 -1.6
vertex -30.8 1.6 -1.6
vertex -29.2 2.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.8 3.7 -1.6
vertex -29.2 2.7 -1.6
vertex -28.9 3.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.6 5.5 -1.6
vertex -27 4.3 -1.6
vertex -25.4 5.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.6 5.5 -1.6
vertex -30.8 3.7 -1.6
vertex -28.9 3.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.6 5.5 -1.6
vertex -28.9 3.7 -1.6
vertex -28 4.3 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.6 5.5 -1.6
vertex -28 4.3 -1.6
vertex -27 4.3 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -37.3 1.2 -1.6
vertex -38.5 -7.9 -1.6
vertex -37.4 -8.4 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 6.7 -1.6
vertex -29.6 5.5 -1.6
vertex -25.4 5.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 6.7 -1.6
vertex -33 5.5 -1.6
vertex -29.6 5.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38.5 1.2 -1.6
vertex -38.5 -7.9 -1.6
vertex -37.3 1.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.2 4.9 -1.6
vertex -33 5.5 -1.6
vertex -33 6.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.8 3.3 -1.6
vertex -38.5 1.2 -1.6
vertex -37.3 1.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -37.8 3.9 -1.6
vertex -38.5 1.2 -1.6
vertex -36.8 3.3 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 5.9 -1.6
vertex -36.8 3.3 -1.6
vertex -35.2 4.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 5.9 -1.6
vertex -35.2 4.9 -1.6
vertex -33 6.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.8 5.9 -1.6
vertex -37.8 3.9 -1.6
vertex -36.8 3.3 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 6.7 -1.6
vertex 16.5 5.9 -1.6
vertex 33.4 6.7 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 6.7 -1.6
vertex -13 5.9 -1.6
vertex 16.5 5.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 6.7 -1.6
vertex -25.4 5.5 -1.6
vertex -13 5.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.9 -78.5 -1.6
vertex 27.9 -79.7 -1.6
vertex 45.2 -78.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.8 -71.1 -1.6
vertex 51 -20 -1.6
vertex 49.8 -20.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.7 5.5 -1.6
vertex 16.5 5.9 -1.6
vertex 16.5 5.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13 5.5 -1.6
vertex -13 5.9 -1.6
vertex -25.4 5.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -49.4 -20.5 -1.6
vertex -50.6 -20 -1.6
vertex -49.5 -71.1 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.9 -78.5 -1.6
vertex -45.4 -79.7 -1.6
vertex -0.6 -78.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 23.8 -79.7 -1.6
vertex -0.6 -78.5 -1.6
vertex -45.4 -79.7 -1.6
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 51 -20 -4.6
vertex 38.9 -7.9 -4.6
vertex 38.9 -7.9 -1.6
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 51 -20 -4.6
vertex 38.9 -7.9 -1.6
vertex 51 -20 -1.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.3 -74.6 -4.6
vertex 51 -74.4 -4.6
vertex 45.7 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.3 -74.6 -4.6
vertex 48.2 -74 -4.6
vertex 51 -74.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 48.5 -73 -4.6
vertex 51 -74.4 -4.6
vertex 48.2 -74 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 46.3 -74.6 -4.6
vertex 47.3 -74.6 -4.6
vertex 45.7 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 48.2 -72 -4.6
vertex 51 -74.4 -4.6
vertex 48.5 -73 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.4 -74 -4.6
vertex 46.3 -74.6 -4.6
vertex 45.7 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.1 -73 -4.6
vertex 45.4 -74 -4.6
vertex 45.7 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.4 -63 -4.6
vertex 45.1 -73 -4.6
vertex 45.7 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.4 -63 -4.6
vertex 45.4 -72 -4.6
vertex 45.1 -73 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 15.6 -63.6 -4.6
vertex 16.4 -63 -4.6
vertex 45.7 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.8 -62 -4.6
vertex 46.3 -71.4 -4.6
vertex 45.4 -72 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.8 -62 -4.6
vertex 45.4 -72 -4.6
vertex 16.4 -63 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.5 -63.6 -4.6
vertex 15.6 -63.6 -4.6
vertex 45.7 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.4 -61 -4.6
vertex 46.3 -71.4 -4.6
vertex 16.8 -62 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51 -20 -4.6
vertex 51 -74.4 -4.6
vertex 48.2 -72 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51 -20 -4.6
vertex 47.3 -71.4 -4.6
vertex 46.3 -71.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51 -20 -4.6
vertex 48.2 -72 -4.6
vertex 47.3 -71.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51 -20 -4.6
vertex 46.3 -71.4 -4.6
vertex 16.4 -61 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.1 -52.3 -4.6
vertex 14.5 -60.4 -4.6
vertex 13.7 -61 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.1 -52.3 -4.6
vertex 15.6 -60.4 -4.6
vertex 14.5 -60.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 2.8 -55.4 -4.6
vertex 13.4 -62 -4.6
vertex 13.7 -63 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 2.8 -55.4 -4.6
vertex 13.7 -61 -4.6
vertex 13.4 -62 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 2.8 -55.4 -4.6
vertex 7.1 -52.3 -4.6
vertex 13.7 -61 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 8.7 -47.4 -4.6
vertex 51 -20 -4.6
vertex 16.4 -61 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 8.7 -47.4 -4.6
vertex 16.4 -61 -4.6
vertex 15.6 -60.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 8.7 -47.4 -4.6
vertex 15.6 -60.4 -4.6
vertex 7.1 -52.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -2.4 -55.4 -4.6
vertex 2.8 -55.4 -4.6
vertex 13.7 -63 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.1 -42.4 -4.6
vertex 51 -20 -4.6
vertex 8.7 -47.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -14.7 -63 -4.6
vertex 13.7 -63 -4.6
vertex 14.5 -63.6 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -14.7 -63 -4.6
vertex -2.4 -55.4 -4.6
vertex 13.7 -63 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15.5 -63.6 -4.6
vertex -14.7 -63 -4.6
vertex 14.5 -63.6 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -14.4 -62 -4.6
vertex -2.4 -55.4 -4.6
vertex -14.7 -63 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 38.9 -7.9 -4.6
vertex 51 -20 -4.6
vertex 7.1 -42.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -14.7 -61 -4.6
vertex -2.4 -55.4 -4.6
vertex -14.4 -62 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -6.7 -52.3 -4.6
vertex -2.4 -55.4 -4.6
vertex -14.7 -61 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15.5 -60.4 -4.6
vertex -6.7 -52.3 -4.6
vertex -14.7 -61 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -8.3 -47.4 -4.6
vertex -15.5 -60.4 -4.6
vertex -16.6 -60.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -8.3 -47.4 -4.6
vertex -6.7 -52.3 -4.6
vertex -15.5 -60.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -79.7 -4.6
vertex 14.5 -63.6 -4.6
vertex 45.7 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -79.7 -4.6
vertex -16.6 -63.6 -4.6
vertex -15.5 -63.6 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -79.7 -4.6
vertex -15.5 -63.6 -4.6
vertex 14.5 -63.6 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -46 -74.6 -4.6
vertex -45.1 -74 -4.6
vertex -45.4 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -44.8 -73 -4.6
vertex -17.4 -63 -4.6
vertex -16.6 -63.6 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -44.8 -73 -4.6
vertex -16.6 -63.6 -4.6
vertex -45.4 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -44.8 -73 -4.6
vertex -45.4 -79.7 -4.6
vertex -45.1 -74 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47 -74.6 -4.6
vertex -46 -74.6 -4.6
vertex -45.4 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.2 1.7 -4.6
vertex 38.9 1.2 -4.6
vertex 38.9 -7.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.3 1.1 -4.6
vertex 29.2 1.7 -4.6
vertex 38.9 -7.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.1 -72 -4.6
vertex -17.8 -62 -4.6
vertex -17.4 -63 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.1 -72 -4.6
vertex -17.4 -63 -4.6
vertex -44.8 -73 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.5 2.7 -4.6
vertex 36.1 5.9 -4.6
vertex 38.1 3.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.5 2.7 -4.6
vertex 38.1 3.9 -4.6
vertex 38.9 1.2 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.5 2.7 -4.6
vertex 38.9 1.2 -4.6
vertex 29.2 1.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 33.4 6.7 -4.6
vertex 36.1 5.9 -4.6
vertex 29.5 2.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.3 1.1 -4.6
vertex 28.3 1.1 -4.6
vertex 38.9 -7.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.3 1.1 -4.6
vertex 7.1 -42.4 -4.6
vertex 2.8 -39.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.3 1.1 -4.6
vertex 38.9 -7.9 -4.6
vertex 7.1 -42.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.2 3.7 -4.6
vertex 33.4 6.7 -4.6
vertex 29.5 2.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -46 -71.4 -4.6
vertex -17.8 -62 -4.6
vertex -45.1 -72 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -46 -71.4 -4.6
vertex -17.4 -61 -4.6
vertex -17.8 -62 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.4 1.7 -4.6
vertex 27.3 1.1 -4.6
vertex 2.8 -39.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.3 4.3 -4.6
vertex 33.4 6.7 -4.6
vertex 29.2 3.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -74.4 -4.6
vertex -47 -74.6 -4.6
vertex -45.4 -79.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -74.4 -4.6
vertex -47.9 -74 -4.6
vertex -47 -74.6 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -74.4 -4.6
vertex -48.2 -73 -4.6
vertex -47.9 -74 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -74.4 -4.6
vertex -47.9 -72 -4.6
vertex -48.2 -73 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.3 4.3 -4.6
vertex 33.4 6.7 -4.6
vertex 28.3 4.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -14.7 -31.9 -4.6
vertex -2.4 -39.3 -4.6
vertex -6.7 -42.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15.5 -32.5 -4.6
vertex -14.7 -31.9 -4.6
vertex -6.7 -42.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -14.4 -30.9 -4.6
vertex -2.4 -39.3 -4.6
vertex -14.7 -31.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -16.6 -32.5 -4.6
vertex -6.7 -42.4 -4.6
vertex -8.3 -47.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -16.6 -32.5 -4.6
vertex -15.5 -32.5 -4.6
vertex -6.7 -42.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -16.6 -32.5 -4.6
vertex -8.3 -47.4 -4.6
vertex -16.6 -60.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -14.7 -29.9 -4.6
vertex -2.4 -39.3 -4.6
vertex -14.4 -30.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -14.7 -29.9 -4.6
vertex 2.8 -39.3 -4.6
vertex -2.4 -39.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -14.7 -29.9 -4.6
vertex 26.4 1.7 -4.6
vertex 2.8 -39.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -17.4 -31.9 -4.6
vertex -16.6 -32.5 -4.6
vertex -16.6 -60.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -17.4 -31.9 -4.6
vertex -16.6 -60.4 -4.6
vertex -17.4 -61 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -17.4 -31.9 -4.6
vertex -17.4 -61 -4.6
vertex -46 -71.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15.5 -29.3 -4.6
vertex 26.4 1.7 -4.6
vertex -14.7 -29.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.1 1.7 -4.6
vertex 26.4 1.7 -4.6
vertex -15.5 -29.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.1 1.7 -4.6
vertex 26.1 2.7 -4.6
vertex 26.4 1.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.1 1.7 -4.6
vertex -15.5 -29.3 -4.6
vertex -16.6 -29.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27 1.1 -4.6
vertex -26.1 1.7 -4.6
vertex -16.6 -29.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -25.8 2.7 -4.6
vertex 26.1 2.7 -4.6
vertex -26.1 1.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.1 3.7 -4.6
vertex 26.1 2.7 -4.6
vertex -25.8 2.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.1 3.7 -4.6
vertex 26.4 3.7 -4.6
vertex 26.1 2.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.1 3.7 -4.6
vertex 27.3 4.3 -4.6
vertex 26.4 3.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -4.6
vertex -47.9 -72 -4.6
vertex -50.6 -74.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -4.6
vertex -17.4 -31.9 -4.6
vertex -46 -71.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -4.6
vertex -47 -71.4 -4.6
vertex -47.9 -72 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -4.6
vertex -46 -71.4 -4.6
vertex -47 -71.4 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -4.6
vertex -17.8 -30.9 -4.6
vertex -17.4 -31.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50.6 -20 -4.6
vertex -17.4 -29.9 -4.6
vertex -17.8 -30.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 -7.9 -4.6
vertex -27 1.1 -4.6
vertex -16.6 -29.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 -7.9 -4.6
vertex -17.4 -29.9 -4.6
vertex -50.6 -20 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 -7.9 -4.6
vertex -16.6 -29.3 -4.6
vertex -17.4 -29.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 -7.9 -4.6
vertex -28 1.1 -4.6
vertex -27 1.1 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 -7.9 -4.6
vertex -28.9 1.7 -4.6
vertex -28 1.1 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27 4.3 -4.6
vertex 27.3 4.3 -4.6
vertex -26.1 3.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 1.2 -4.6
vertex -28.9 1.7 -4.6
vertex -38.5 -7.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.5 1.2 -4.6
vertex -29.2 2.7 -4.6
vertex -28.9 1.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 6.7 -4.6
vertex -28.9 3.7 -4.6
vertex -29.2 2.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 6.7 -4.6
vertex -28 4.3 -4.6
vertex -28.9 3.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 6.7 -4.6
vertex -27 4.3 -4.6
vertex -28 4.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -37.8 3.9 -4.6
vertex -29.2 2.7 -4.6
vertex -38.5 1.2 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 5.9 -4.6
vertex -33 6.7 -4.6
vertex -29.2 2.7 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.8 5.9 -4.6
vertex -29.2 2.7 -4.6
vertex -37.8 3.9 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 6.7 -4.6
vertex 33.4 6.7 -4.6
vertex 27.3 4.3 -4.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 6.7 -4.6
vertex 27.3 4.3 -4.6
vertex -27 4.3 -4.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 33.4 6.7 -4.6
vertex -33 6.7 -4.6
vertex -33 6.7 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 33.4 6.7 -4.6
vertex -33 6.7 -1.6
vertex 33.4 6.7 -1.6
endloop
endfacet
facet normal -0.97 0.26 0
outer loop
vertex -37.8 3.9 -4.6
vertex -38.5 1.2 -4.6
vertex -38.5 1.2 -1.6
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -35.8 5.9 -4.6
vertex -37.8 3.9 -1.6
vertex -35.8 5.9 -1.6
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -35.8 5.9 -4.6
vertex -37.8 3.9 -4.6
vertex -37.8 3.9 -1.6
endloop
endfacet
facet normal -0.26 0.97 0
outer loop
vertex -33 6.7 -4.6
vertex -35.8 5.9 -1.6
vertex -33 6.7 -1.6
endloop
endfacet
facet normal -0.26 0.97 0
outer loop
vertex -33 6.7 -4.6
vertex -35.8 5.9 -4.6
vertex -35.8 5.9 -1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -38.5 1.2 -4.6
vertex -38.5 -7.9 -4.6
vertex -38.5 -7.9 -1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -38.5 1.2 -4.6
vertex -38.5 -7.9 -1.6
vertex -38.5 1.2 -1.6
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -38.5 -7.9 -4.6
vertex -50.6 -20 -4.6
vertex -50.6 -20 -1.6
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -38.5 -7.9 -4.6
vertex -50.6 -20 -1.6
vertex -38.5 -7.9 -1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -50.6 -20 -4.6
vertex -50.6 -74.4 -4.6
vertex -50.6 -74.4 -1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -50.6 -20 -4.6
vertex -50.6 -74.4 -1.6
vertex -50.6 -20 -1.6
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex -50.6 -74.4 -4.6
vertex -45.4 -79.7 -4.6
vertex -45.4 -79.7 -1.6
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex -50.6 -74.4 -4.6
vertex -45.4 -79.7 -1.6
vertex -50.6 -74.4 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27.9 -79.7 -3.4
vertex 45.7 -79.7 -4.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27.9 -79.7 -3.4
vertex 45.7 -79.7 -1.6
vertex 27.9 -79.7 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -45.4 -79.7 -1.6
vertex 23.8 -79.7 -3.4
vertex 23.8 -79.7 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -45.4 -79.7 -4.6
vertex 23.8 -79.7 -3.4
vertex -45.4 -79.7 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -45.4 -79.7 -4.6
vertex 45.7 -79.7 -4.6
vertex 27.9 -79.7 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -45.4 -79.7 -4.6
vertex 27.9 -79.7 -3.4
vertex 23.8 -79.7 -3.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 51 -74.4 -4.6
vertex 51 -20 -4.6
vertex 51 -20 -1.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 51 -74.4 -4.6
vertex 51 -20 -1.6
vertex 51 -74.4 -1.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 23.8 -79.7 -1.6
vertex 23.8 -79.7 -3.4
vertex 23.8 -78.5 -3.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 23.8 -79.7 -1.6
vertex 23.8 -78.5 -3.4
vertex 23.8 -78.5 -1.6
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex 45.7 -79.7 -4.6
vertex 51 -74.4 -4.6
vertex 51 -74.4 -1.6
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex 45.7 -79.7 -4.6
vertex 51 -74.4 -1.6
vertex 45.7 -79.7 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 1 -78.5 -3.4
vertex 23.8 -78.5 -1.6
vertex 23.8 -78.5 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 1 -78.5 -3.4
vertex 1 -78.5 -1.6
vertex 23.8 -78.5 -1.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 1 -78.5 -1.6
vertex 1 -78.5 -3.4
vertex 1 -66.6 -3.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 1 -78.5 -1.6
vertex 1 -66.6 -3.4
vertex 1 -66.6 -1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.9 -79.7 -1.6
vertex 27.9 -78.5 -3.4
vertex 27.9 -79.7 -3.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.9 -79.7 -1.6
vertex 27.9 -78.5 -1.6
vertex 27.9 -78.5 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27.9 -78.5 -3.4
vertex 45.2 -78.5 -1.6
vertex 45.2 -78.5 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27.9 -78.5 -3.4
vertex 27.9 -78.5 -1.6
vertex 45.2 -78.5 -1.6
endloop
endfacet
facet normal 0.64 0.77 0
outer loop
vertex 49.8 -71.1 -3.4
vertex 48.1 -69.8 -1.6
vertex 49.8 -71.1 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 42 -48.1 -3.4
vertex 19.5 -48.1 -1.6
vertex 19.5 -48.1 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 42 -48.1 -1.6
vertex 19.5 -48.1 -1.6
vertex 42 -48.1 -3.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 49.8 -71.1 -1.6
vertex 49.8 -20.5 -1.6
vertex 49.8 -20.5 -3.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 49.8 -71.1 -3.4
vertex 49.8 -71.1 -1.6
vertex 49.8 -20.5 -3.4
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 49.8 -20.5 -1.6
vertex 37.6 -8.4 -1.6
vertex 37.6 -8.4 -3.4
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 49.8 -20.5 -3.4
vertex 49.8 -20.5 -1.6
vertex 37.6 -8.4 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 42 -46.6 -3.4
vertex 19.5 -46.5 -3.4
vertex 19.5 -46.6 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 42 -46.6 -1.6
vertex 42 -46.6 -3.4
vertex 19.5 -46.6 -1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 37.6 -8.4 -3.4
vertex 37.6 1.2 -1.6
vertex 37.6 1.2 -3.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 37.6 -8.4 -3.4
vertex 37.6 -8.4 -1.6
vertex 37.6 1.2 -1.6
endloop
endfacet
facet normal 0.94 0.34 0
outer loop
vertex 19.5 -46.5 -3.4
vertex 15.5 -35.6 -1.6
vertex 19.5 -46.6 -1.6
endloop
endfacet
facet normal 0.57 0.82 0
outer loop
vertex 15.5 -35.6 -3.4
vertex 6 -28.9 -1.6
vertex 15.5 -35.6 -1.6
endloop
endfacet
facet normal 0.94 0.34 0
outer loop
vertex 15.5 -35.6 -3.4
vertex 15.5 -35.6 -1.6
vertex 19.5 -46.5 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 6 -28.9 -3.4
vertex -5.6 -28.9 -1.6
vertex 6 -28.9 -1.6
endloop
endfacet
facet normal 0.57 0.82 0
outer loop
vertex 6 -28.9 -3.4
vertex 6 -28.9 -1.6
vertex 15.5 -35.6 -3.4
endloop
endfacet
facet normal -0.57 0.82 0
outer loop
vertex -5.6 -28.9 -3.4
vertex -15.1 -35.6 -1.6
vertex -5.6 -28.9 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -5.6 -28.9 -3.4
vertex -5.6 -28.9 -1.6
vertex 6 -28.9 -3.4
endloop
endfacet
facet normal -0.57 0.82 0
outer loop
vertex -15.1 -35.6 -3.4
vertex -15.1 -35.6 -1.6
vertex -5.6 -28.9 -3.4
endloop
endfacet
facet normal -0.94 0.34 0
outer loop
vertex -19.1 -46.6 -3.4
vertex -19.1 -46.5 -1.6
vertex -15.1 -35.6 -1.6
endloop
endfacet
facet normal -0.94 0.34 0
outer loop
vertex -19.1 -46.6 -3.4
vertex -15.1 -35.6 -1.6
vertex -15.1 -35.6 -3.4
endloop
endfacet
facet normal -0.26 -0.97 0
outer loop
vertex 35.5 4.9 -3.4
vertex 33.3 5.5 -1.6
vertex 33.3 5.5 -3.4
endloop
endfacet
facet normal -0.26 -0.97 0
outer loop
vertex 35.5 4.9 -3.4
vertex 35.5 4.9 -1.6
vertex 33.3 5.5 -1.6
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 37.1 3.3 -3.4
vertex 35.5 4.9 -1.6
vertex 35.5 4.9 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -19.1 -46.5 -1.6
vertex -19.1 -46.6 -3.4
vertex -42 -46.6 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -19.1 -46.5 -1.6
vertex -42 -46.6 -3.4
vertex -42 -46.6 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 33.3 5.5 -1.6
vertex 29.9 5.5 -1.6
vertex 29.9 5.5 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 33.3 5.5 -3.4
vertex 33.3 5.5 -1.6
vertex 29.9 5.5 -3.4
endloop
endfacet
facet normal -0.82 0.57 0
outer loop
vertex 25.7 5.5 -3.4
vertex 24.5 3.7 -1.6
vertex 25.7 5.5 -1.6
endloop
endfacet
facet normal -0.82 0.57 0
outer loop
vertex 24.5 3.7 -3.4
vertex 24.5 3.7 -1.6
vertex 25.7 5.5 -3.4
endloop
endfacet
facet normal 0.82 0.57 0
outer loop
vertex 29.9 5.5 -3.4
vertex 29.9 5.5 -1.6
vertex 31.1 3.7 -1.6
endloop
endfacet
facet normal 0.82 0.57 0
outer loop
vertex 29.9 5.5 -3.4
vertex 31.1 3.7 -1.6
vertex 31.1 3.7 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -19.1 -48.2 -1.6
vertex -42 -48.1 -3.4
vertex -19.1 -48.1 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -19.1 -48.2 -1.6
vertex -42 -48.1 -1.6
vertex -42 -48.1 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 25.7 5.5 -3.4
vertex 16.5 5.5 -1.6
vertex 16.5 5.5 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 25.7 5.5 -3.4
vertex 25.7 5.5 -1.6
vertex 16.5 5.5 -1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 16.5 5.9 -1.6
vertex 16.5 5.9 -3.4
vertex 16.5 5.5 -3.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 16.5 5.5 -1.6
vertex 16.5 5.9 -1.6
vertex 16.5 5.5 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 16.5 5.9 -1.6
vertex -13 5.9 -3.4
vertex 16.5 5.9 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 16.5 5.9 -1.6
vertex -13 5.9 -1.6
vertex -13 5.9 -3.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -13 5.5 -1.6
vertex -13 5.5 -3.4
vertex -13 5.9 -3.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -13 5.5 -1.6
vertex -13 5.9 -3.4
vertex -13 5.9 -1.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -0.6 -78.5 -1.6
vertex -0.6 -66.6 -3.4
vertex -0.6 -78.5 -3.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -0.6 -78.5 -1.6
vertex -0.6 -66.6 -1.6
vertex -0.6 -66.6 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -13 5.5 -1.6
vertex -25.4 5.5 -1.6
vertex -25.4 5.5 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -13 5.5 -3.4
vertex -13 5.5 -1.6
vertex -25.4 5.5 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -44.9 -78.5 -3.4
vertex -0.6 -78.5 -1.6
vertex -0.6 -78.5 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -44.9 -78.5 -3.4
vertex -44.9 -78.5 -1.6
vertex -0.6 -78.5 -1.6
endloop
endfacet
facet normal -0.82 0.57 0
outer loop
vertex -29.6 5.5 -3.4
vertex -30.8 3.7 -1.6
vertex -29.6 5.5 -1.6
endloop
endfacet
facet normal -0.82 0.57 0
outer loop
vertex -30.8 3.7 -3.4
vertex -30.8 3.7 -1.6
vertex -29.6 5.5 -3.4
endloop
endfacet
facet normal 0.82 0.57 0
outer loop
vertex -25.4 5.5 -3.4
vertex -25.4 5.5 -1.6
vertex -24.2 3.7 -1.6
endloop
endfacet
facet normal 0.82 0.57 0
outer loop
vertex -25.4 5.5 -3.4
vertex -24.2 3.7 -1.6
vertex -24.2 3.7 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -29.6 5.5 -3.4
vertex -33 5.5 -1.6
vertex -33 5.5 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -29.6 5.5 -3.4
vertex -29.6 5.5 -1.6
vertex -33 5.5 -1.6
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -35.2 4.9 -3.4
vertex -35.2 4.9 -1.6
vertex -36.8 3.3 -1.6
endloop
endfacet
facet normal 0.26 -0.97 0
outer loop
vertex -33 5.5 -3.4
vertex -33 5.5 -1.6
vertex -35.2 4.9 -1.6
endloop
endfacet
facet normal 0.26 -0.97 0
outer loop
vertex -33 5.5 -3.4
vertex -35.2 4.9 -1.6
vertex -35.2 4.9 -3.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -49.4 -20.5 -1.6
vertex -49.5 -71.1 -1.6
vertex -49.4 -71.1 -3.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -49.4 -20.5 -3.4
vertex -49.4 -20.5 -1.6
vertex -49.4 -71.1 -3.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -37.3 1.2 -1.6
vertex -37.4 -8.4 -1.6
vertex -37.4 -8.4 -3.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -37.3 1.2 -3.4
vertex -37.3 1.2 -1.6
vertex -37.4 -8.4 -3.4
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -37.4 -8.4 -1.6
vertex -49.4 -20.5 -1.6
vertex -49.4 -20.5 -3.4
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -37.4 -8.4 -3.4
vertex -37.4 -8.4 -1.6
vertex -49.4 -20.5 -3.4
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex 48.2 -72 -4.6
vertex 48.5 -73 -4.6
vertex 48.5 -73 -1.6
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 47.3 -71.4 -4.6
vertex 48.2 -72 -4.6
vertex 48.2 -72 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 46.3 -71.4 -4.6
vertex 47.3 -71.4 -4.6
vertex 47.3 -71.4 -1.6
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex 45.4 -72 -4.6
vertex 46.3 -71.4 -4.6
vertex 46.3 -71.4 -1.6
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex 45.1 -73 -4.6
vertex 45.4 -72 -4.6
vertex 45.4 -72 -1.6
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex 45.4 -74 -4.6
vertex 45.1 -73 -4.6
vertex 45.1 -73 -1.6
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex 46.3 -74.6 -4.6
vertex 45.4 -74 -4.6
vertex 45.4 -74 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 47.3 -74.6 -4.6
vertex 46.3 -74.6 -4.6
vertex 47.3 -74.6 -1.6
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex 48.2 -74 -4.6
vertex 47.3 -74.6 -4.6
vertex 47.3 -74.6 -1.6
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex 48.5 -73 -4.6
vertex 48.2 -74 -4.6
vertex 48.5 -73 -1.6
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex 16.4 -61 -4.6
vertex 16.8 -62 -4.6
vertex 16.8 -62 -1.6
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 15.6 -60.4 -4.6
vertex 16.4 -61 -4.6
vertex 16.4 -61 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 14.5 -60.4 -4.6
vertex 15.6 -60.4 -4.6
vertex 15.6 -60.4 -1.6
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex 13.7 -61 -4.6
vertex 14.5 -60.4 -4.6
vertex 14.5 -60.4 -1.6
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex 13.4 -62 -4.6
vertex 13.7 -61 -4.6
vertex 13.7 -61 -1.6
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex 13.7 -63 -4.6
vertex 13.4 -62 -4.6
vertex 13.4 -62 -1.6
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex 14.5 -63.6 -4.6
vertex 13.7 -63 -4.6
vertex 13.7 -63 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 15.6 -63.6 -4.6
vertex 14.5 -63.6 -4.6
vertex 15.6 -63.6 -1.6
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex 16.4 -63 -4.6
vertex 15.6 -63.6 -4.6
vertex 15.6 -63.6 -1.6
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex 16.8 -62 -4.6
vertex 16.4 -63 -4.6
vertex 16.8 -62 -1.6
endloop
endfacet
facet normal -0.93 0.38 0
outer loop
vertex 13.9 -58.7 -3.4
vertex 13.9 -58.7 -1.6
vertex 17.9 -48.8 -1.6
endloop
endfacet
facet normal -0.97 -0.22 0
outer loop
vertex 17.9 -48.8 -3.4
vertex 17.9 -48.8 -1.6
vertex 15.5 -38.3 -1.6
endloop
endfacet
facet normal -0.93 0.38 0
outer loop
vertex 17.9 -48.8 -3.4
vertex 13.9 -58.7 -3.4
vertex 17.9 -48.8 -1.6
endloop
endfacet
facet normal -0.67 -0.74 0
outer loop
vertex 15.5 -38.3 -3.4
vertex 15.5 -38.3 -1.6
vertex 7.6 -31.2 -1.6
endloop
endfacet
facet normal -0.97 -0.22 0
outer loop
vertex 15.5 -38.3 -3.4
vertex 17.9 -48.8 -3.4
vertex 15.5 -38.3 -1.6
endloop
endfacet
facet normal -0.12 -0.99 0
outer loop
vertex 7.6 -31.2 -3.4
vertex 7.6 -31.2 -1.6
vertex -3 -29.8 -1.6
endloop
endfacet
facet normal -0.67 -0.74 0
outer loop
vertex 7.6 -31.2 -3.4
vertex 15.5 -38.3 -3.4
vertex 7.6 -31.2 -1.6
endloop
endfacet
facet normal 0.47 -0.88 0
outer loop
vertex -3 -29.8 -3.4
vertex -3 -29.8 -1.6
vertex -12.5 -34.8 -1.6
endloop
endfacet
facet normal -0.12 -0.99 0
outer loop
vertex -3 -29.8 -3.4
vertex 7.6 -31.2 -3.4
vertex -3 -29.8 -1.6
endloop
endfacet
facet normal 0.89 -0.46 0
outer loop
vertex -12.5 -34.8 -3.4
vertex -12.5 -34.8 -1.6
vertex -17.3 -44.4 -1.6
endloop
endfacet
facet normal 0.47 -0.88 0
outer loop
vertex -12.5 -34.8 -3.4
vertex -3 -29.8 -3.4
vertex -12.5 -34.8 -1.6
endloop
endfacet
facet normal 0.99 0.14 0
outer loop
vertex -17.3 -44.4 -3.4
vertex -17.3 -44.4 -1.6
vertex -15.9 -55 -1.6
endloop
endfacet
facet normal 0.89 -0.46 0
outer loop
vertex -17.3 -44.4 -3.4
vertex -12.5 -34.8 -3.4
vertex -17.3 -44.4 -1.6
endloop
endfacet
facet normal 0.73 0.68 0
outer loop
vertex -15.9 -55 -3.4
vertex -15.9 -55 -1.6
vertex -8.6 -62.8 -1.6
endloop
endfacet
facet normal 0.99 0.14 0
outer loop
vertex -15.9 -55 -3.4
vertex -17.3 -44.4 -3.4
vertex -15.9 -55 -1.6
endloop
endfacet
facet normal 0.21 0.98 0
outer loop
vertex -8.6 -62.8 -3.4
vertex -8.6 -62.8 -1.6
vertex 1.9 -65.1 -1.6
endloop
endfacet
facet normal 0.73 0.68 0
outer loop
vertex -8.6 -62.8 -3.4
vertex -15.9 -55 -3.4
vertex -8.6 -62.8 -1.6
endloop
endfacet
facet normal -0.39 0.92 0
outer loop
vertex 1.9 -65.1 -3.4
vertex 1.9 -65.1 -1.6
vertex 11.7 -60.9 -1.6
endloop
endfacet
facet normal 0.21 0.98 0
outer loop
vertex 1.9 -65.1 -3.4
vertex -8.6 -62.8 -3.4
vertex 1.9 -65.1 -1.6
endloop
endfacet
facet normal -0.39 0.92 0
outer loop
vertex 11.7 -60.9 -3.4
vertex 1.9 -65.1 -3.4
vertex 11.7 -60.9 -1.6
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex -14.7 -61 -4.6
vertex -14.4 -62 -4.6
vertex -14.4 -62 -1.6
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex -15.5 -60.4 -4.6
vertex -14.7 -61 -4.6
vertex -14.7 -61 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -16.6 -60.4 -4.6
vertex -15.5 -60.4 -4.6
vertex -15.5 -60.4 -1.6
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -17.4 -61 -4.6
vertex -16.6 -60.4 -4.6
vertex -16.6 -60.4 -1.6
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -17.8 -62 -4.6
vertex -17.4 -61 -4.6
vertex -17.4 -61 -1.6
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -17.4 -63 -4.6
vertex -17.8 -62 -4.6
vertex -17.8 -62 -1.6
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -16.6 -63.6 -4.6
vertex -17.4 -63 -4.6
vertex -17.4 -63 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -15.5 -63.6 -4.6
vertex -16.6 -63.6 -4.6
vertex -15.5 -63.6 -1.6
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex -14.7 -63 -4.6
vertex -15.5 -63.6 -4.6
vertex -15.5 -63.6 -1.6
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex -14.4 -62 -4.6
vertex -14.7 -63 -4.6
vertex -14.4 -62 -1.6
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex -45.1 -72 -4.6
vertex -44.8 -73 -4.6
vertex -44.8 -73 -1.6
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex -46 -71.4 -4.6
vertex -45.1 -72 -4.6
vertex -45.1 -72 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -47 -71.4 -4.6
vertex -46 -71.4 -4.6
vertex -46 -71.4 -1.6
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -47.9 -72 -4.6
vertex -47 -71.4 -4.6
vertex -47 -71.4 -1.6
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -48.2 -73 -4.6
vertex -47.9 -72 -4.6
vertex -47.9 -72 -1.6
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -47.9 -74 -4.6
vertex -48.2 -73 -4.6
vertex -48.2 -73 -1.6
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -47 -74.6 -4.6
vertex -47.9 -74 -4.6
vertex -47.9 -74 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -46 -74.6 -4.6
vertex -47 -74.6 -4.6
vertex -46 -74.6 -1.6
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex -45.1 -74 -4.6
vertex -46 -74.6 -4.6
vertex -46 -74.6 -1.6
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex -44.8 -73 -4.6
vertex -45.1 -74 -4.6
vertex -44.8 -73 -1.6
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex 29.2 3.7 -4.6
vertex 29.5 2.7 -4.6
vertex 29.5 2.7 -1.6
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 28.3 4.3 -4.6
vertex 29.2 3.7 -1.6
vertex 28.3 4.3 -1.6
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 28.3 4.3 -4.6
vertex 29.2 3.7 -4.6
vertex 29.2 3.7 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27.3 4.3 -4.6
vertex 28.3 4.3 -1.6
vertex 27.3 4.3 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27.3 4.3 -4.6
vertex 28.3 4.3 -4.6
vertex 28.3 4.3 -1.6
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex 26.4 3.7 -4.6
vertex 27.3 4.3 -4.6
vertex 27.3 4.3 -1.6
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex 26.1 2.7 -4.6
vertex 26.4 3.7 -4.6
vertex 26.4 3.7 -1.6
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex 26.4 1.7 -4.6
vertex 26.1 2.7 -4.6
vertex 26.1 2.7 -1.6
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex 27.3 1.1 -4.6
vertex 26.4 1.7 -4.6
vertex 26.4 1.7 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 28.3 1.1 -4.6
vertex 27.3 1.1 -4.6
vertex 28.3 1.1 -1.6
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex 29.2 1.7 -4.6
vertex 28.3 1.1 -4.6
vertex 28.3 1.1 -1.6
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex 29.5 2.7 -4.6
vertex 29.2 1.7 -4.6
vertex 29.5 2.7 -1.6
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex -26.1 3.7 -4.6
vertex -25.8 2.7 -4.6
vertex -25.8 2.7 -1.6
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex -27 4.3 -4.6
vertex -26.1 3.7 -1.6
vertex -27 4.3 -1.6
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex -27 4.3 -4.6
vertex -26.1 3.7 -4.6
vertex -26.1 3.7 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -28 4.3 -4.6
vertex -27 4.3 -1.6
vertex -28 4.3 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -28 4.3 -4.6
vertex -27 4.3 -4.6
vertex -27 4.3 -1.6
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -28.9 3.7 -4.6
vertex -28 4.3 -4.6
vertex -28 4.3 -1.6
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -29.2 2.7 -4.6
vertex -28.9 3.7 -4.6
vertex -28.9 3.7 -1.6
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -28.9 1.7 -4.6
vertex -29.2 2.7 -4.6
vertex -29.2 2.7 -1.6
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -28 1.1 -4.6
vertex -28.9 1.7 -4.6
vertex -28.9 1.7 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -27 1.1 -4.6
vertex -28 1.1 -4.6
vertex -27 1.1 -1.6
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex -26.1 1.7 -4.6
vertex -27 1.1 -4.6
vertex -27 1.1 -1.6
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex -25.8 2.7 -4.6
vertex -26.1 1.7 -4.6
vertex -25.8 2.7 -1.6
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex 7.1 -42.4 -4.6
vertex 8.7 -47.4 -4.6
vertex 8.7 -47.4 -3.4
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex 7.1 -42.4 -4.6
vertex 8.7 -47.4 -3.4
vertex 7.1 -42.4 -3.4
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 2.8 -39.3 -4.6
vertex 7.1 -42.4 -3.4
vertex 2.8 -39.3 -3.4
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 2.8 -39.3 -4.6
vertex 7.1 -42.4 -4.6
vertex 7.1 -42.4 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -2.4 -39.3 -4.6
vertex 2.8 -39.3 -3.4
vertex -2.4 -39.3 -3.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -2.4 -39.3 -4.6
vertex 2.8 -39.3 -4.6
vertex 2.8 -39.3 -3.4
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -6.7 -42.4 -4.6
vertex -2.4 -39.3 -3.4
vertex -6.7 -42.4 -3.4
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -6.7 -42.4 -4.6
vertex -2.4 -39.3 -4.6
vertex -2.4 -39.3 -3.4
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -8.3 -47.4 -4.6
vertex -6.7 -42.4 -3.4
vertex -8.3 -47.4 -3.4
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -8.3 -47.4 -4.6
vertex -6.7 -42.4 -4.6
vertex -6.7 -42.4 -3.4
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -6.7 -52.3 -4.6
vertex -6.7 -52.3 -3.4
vertex -2.4 -55.4 -3.4
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -6.7 -52.3 -4.6
vertex -8.3 -47.4 -3.4
vertex -6.7 -52.3 -3.4
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -6.7 -52.3 -4.6
vertex -8.3 -47.4 -4.6
vertex -8.3 -47.4 -3.4
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -2.4 -55.4 -4.6
vertex -6.7 -52.3 -4.6
vertex -2.4 -55.4 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 2.8 -55.4 -4.6
vertex -2.4 -55.4 -3.4
vertex 2.8 -55.4 -3.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 2.8 -55.4 -4.6
vertex -2.4 -55.4 -4.6
vertex -2.4 -55.4 -3.4
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex 7.1 -52.3 -4.6
vertex 2.8 -55.4 -3.4
vertex 7.1 -52.3 -3.4
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex 7.1 -52.3 -4.6
vertex 2.8 -55.4 -4.6
vertex 2.8 -55.4 -3.4
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex 8.7 -47.4 -4.6
vertex 7.1 -52.3 -3.4
vertex 8.7 -47.4 -3.4
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex 8.7 -47.4 -4.6
vertex 7.1 -52.3 -4.6
vertex 7.1 -52.3 -3.4
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex -14.7 -29.9 -4.6
vertex -14.4 -30.9 -4.6
vertex -14.4 -30.9 -1.6
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex -15.5 -29.3 -4.6
vertex -14.7 -29.9 -4.6
vertex -14.7 -29.9 -1.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -16.6 -29.3 -4.6
vertex -15.5 -29.3 -4.6
vertex -15.5 -29.3 -1.6
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -17.4 -29.9 -4.6
vertex -16.6 -29.3 -4.6
vertex -16.6 -29.3 -1.6
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -17.8 -30.9 -4.6
vertex -17.4 -29.9 -4.6
vertex -17.4 -29.9 -1.6
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -17.4 -31.9 -4.6
vertex -17.8 -30.9 -4.6
vertex -17.8 -30.9 -1.6
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -16.6 -32.5 -4.6
vertex -17.4 -31.9 -4.6
vertex -17.4 -31.9 -1.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -15.5 -32.5 -4.6
vertex -16.6 -32.5 -4.6
vertex -15.5 -32.5 -1.6
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex -14.7 -31.9 -4.6
vertex -15.5 -32.5 -4.6
vertex -15.5 -32.5 -1.6
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex -14.4 -30.9 -4.6
vertex -14.7 -31.9 -4.6
vertex -14.4 -30.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44.9 -76.1 -3.4
vertex -46.9 -76.5 -3.4
vertex -44.9 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -43.4 -74.6 -3.4
vertex -44.9 -76.1 -3.4
vertex -44.9 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42 -48.1 -3.4
vertex -49.4 -71.1 -3.4
vertex -47.8 -69.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42 -48.1 -3.4
vertex -47.8 -69.8 -3.4
vertex -45.8 -69.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42 -48.1 -3.4
vertex -45.8 -69.6 -3.4
vertex -43.9 -70.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42 -46.6 -3.4
vertex -49.4 -71.1 -3.4
vertex -42 -48.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.6 -64.3 -3.4
vertex -43 -72.5 -3.4
vertex -43.4 -74.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -16.8 -65.4 -3.4
vertex -18.6 -64.3 -3.4
vertex -43.4 -74.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -16.8 -65.4 -3.4
vertex -43.4 -74.6 -3.4
vertex -44.9 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.5 -62.4 -3.4
vertex -42 -48.1 -3.4
vertex -43.9 -70.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.5 -62.4 -3.4
vertex -43 -72.5 -3.4
vertex -18.6 -64.3 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.5 -62.4 -3.4
vertex -43.9 -70.6 -3.4
vertex -43 -72.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.1 -60.3 -3.4
vertex -42 -48.1 -3.4
vertex -19.5 -62.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.6 -78.5 -3.4
vertex -16.8 -65.4 -3.4
vertex -44.9 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.6 -78.5 -3.4
vertex -14.7 -65.2 -3.4
vertex -16.8 -65.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -9 -64.3 -3.4
vertex -12.6 -61.8 -3.4
vertex -13.1 -63.9 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -9 -64.3 -3.4
vertex -13.1 -63.9 -3.4
vertex -14.7 -65.2 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.4 -55.3 -3.4
vertex -19.1 -60.3 -3.4
vertex -17.6 -58.9 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.4 -55.3 -3.4
vertex -17.6 -58.9 -3.4
vertex -15.5 -58.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -4.9 -66 -3.4
vertex -14.7 -65.2 -3.4
vertex -0.6 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -4.9 -66 -3.4
vertex -9 -64.3 -3.4
vertex -14.7 -65.2 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.6 -51.8 -3.4
vertex -42 -48.1 -3.4
vertex -19.1 -60.3 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.6 -51.8 -3.4
vertex -19.1 -60.3 -3.4
vertex -17.4 -55.3 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -49.4 -20.5 -3.4
vertex -49.4 -71.1 -3.4
vertex -42 -46.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.6 -66.6 -3.4
vertex -4.9 -66 -3.4
vertex -0.6 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.1 -48.1 -3.4
vertex -42 -48.1 -3.4
vertex -18.6 -51.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.8 -66.1 -3.4
vertex 1 -66.6 -3.4
vertex 1 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8.4 -64.8 -3.4
vertex 4.8 -66.1 -3.4
vertex 1 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.9 -33 -3.4
vertex -42 -46.6 -3.4
vertex -19.1 -46.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.1 -34.2 -3.4
vertex -18.9 -33 -3.4
vertex -19.1 -46.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.7 -62.9 -3.4
vertex 8.4 -64.8 -3.4
vertex 12.8 -64.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.7 -65.5 -3.4
vertex 1 -78.5 -3.4
vertex 23.8 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.7 -65.5 -3.4
vertex 8.4 -64.8 -3.4
vertex 1 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.7 -65.5 -3.4
vertex 12.8 -64.6 -3.4
vertex 8.4 -64.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.1 -35.6 -3.4
vertex -17.1 -34.2 -3.4
vertex -19.1 -46.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.9 -78.5 -3.4
vertex 23.8 -78.5 -3.4
vertex 23.8 -79.7 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.9 -78.5 -3.4
vertex 23.8 -79.7 -3.4
vertex 27.9 -79.7 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.6 -30.9 -3.4
vertex -49.4 -20.5 -3.4
vertex -42 -46.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.6 -30.9 -3.4
vertex -42 -46.6 -3.4
vertex -18.9 -33 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 -34.2 -3.4
vertex -17.1 -34.2 -3.4
vertex -15.1 -35.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.7 -65.1 -3.4
vertex 14.7 -65.5 -3.4
vertex 23.8 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.9 -28.8 -3.4
vertex -49.4 -20.5 -3.4
vertex -19.6 -30.9 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13.2 -33 -3.4
vertex -15 -34.2 -3.4
vertex -15.1 -35.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -37.4 -8.4 -3.4
vertex -49.4 -20.5 -3.4
vertex -18.9 -28.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 18.2 -63.6 -3.4
vertex 16.7 -65.1 -3.4
vertex 23.8 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 18.2 -63.6 -3.4
vertex 23.8 -78.5 -3.4
vertex 27.9 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.1 -27.6 -3.4
vertex -37.4 -8.4 -3.4
vertex -18.9 -28.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.8 -55.4 -3.4
vertex 15.9 -58.6 -3.4
vertex 17.7 -59.7 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.8 -55.4 -3.4
vertex 17.7 -59.7 -3.4
vertex 18.5 -61.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -5.6 -28.9 -3.4
vertex -13.2 -33 -3.4
vertex -15.1 -35.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -5.6 -28.9 -3.4
vertex -12.6 -30.9 -3.4
vertex -13.2 -33 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -5.6 -28.9 -3.4
vertex -15 -27.6 -3.4
vertex -13.2 -28.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -5.6 -28.9 -3.4
vertex -13.2 -28.8 -3.4
vertex -12.6 -30.9 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19 -51.8 -3.4
vertex 17.8 -55.4 -3.4
vertex 18.5 -61.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.7 -74.6 -3.4
vertex 45.2 -78.5 -3.4
vertex 45.2 -76.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.5 -0.1 -3.4
vertex -37.3 1.2 -3.4
vertex -37.4 -8.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.2 -76.5 -3.4
vertex 45.2 -76.1 -3.4
vertex 45.2 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.8 1.6 -3.4
vertex -37.3 1.2 -3.4
vertex -29.5 -0.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.8 1.6 -3.4
vertex -36.8 3.3 -3.4
vertex -37.3 1.2 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.8 1.6 -3.4
vertex -35.2 4.9 -3.4
vertex -36.8 3.3 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.3 -72.5 -3.4
vertex 27.9 -78.5 -3.4
vertex 43.7 -74.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.5 -0.8 -3.4
vertex -37.4 -8.4 -3.4
vertex -17.1 -27.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.5 -0.8 -3.4
vertex -29.5 -0.1 -3.4
vertex -37.4 -8.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.8 3.7 -3.4
vertex -35.2 4.9 -3.4
vertex -30.8 1.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.8 3.7 -3.4
vertex -33 5.5 -3.4
vertex -35.2 4.9 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.2 -70.6 -3.4
vertex 18.2 -63.6 -3.4
vertex 27.9 -78.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.2 -70.6 -3.4
vertex 27.9 -78.5 -3.4
vertex 43.3 -72.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.2 -70.6 -3.4
vertex 18.5 -61.6 -3.4
vertex 18.2 -63.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.5 -0.1 -3.4
vertex -17.1 -27.6 -3.4
vertex -15 -27.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.5 -0.1 -3.4
vertex -27.5 -0.8 -3.4
vertex -17.1 -27.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.6 5.5 -3.4
vertex -33 5.5 -3.4
vertex -30.8 3.7 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13 5.5 -3.4
vertex -24.2 3.7 -3.4
vertex -24.2 1.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13 5.5 -3.4
vertex -24.2 1.6 -3.4
vertex -25.5 -0.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13 5.5 -3.4
vertex -25.5 -0.1 -3.4
vertex -15 -27.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13 5.5 -3.4
vertex -5.6 -28.9 -3.4
vertex 6 -28.9 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13 5.5 -3.4
vertex -15 -27.6 -3.4
vertex -5.6 -28.9 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42 -48.1 -3.4
vertex 44.2 -70.6 -3.4
vertex 46.1 -69.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42 -48.1 -3.4
vertex 46.1 -69.6 -3.4
vertex 48.1 -69.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42 -48.1 -3.4
vertex 48.1 -69.8 -3.4
vertex 49.8 -71.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42 -48.1 -3.4
vertex 19 -51.8 -3.4
vertex 18.5 -61.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42 -48.1 -3.4
vertex 18.5 -61.6 -3.4
vertex 44.2 -70.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42 -48.1 -3.4
vertex 19.5 -48.1 -3.4
vertex 19 -51.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42 -46.6 -3.4
vertex 42 -48.1 -3.4
vertex 49.8 -71.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42 -46.6 -3.4
vertex 15.5 -35.6 -3.4
vertex 19.5 -46.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.5 5.5 -3.4
vertex -13 5.5 -3.4
vertex 6 -28.9 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.5 5.9 -3.4
vertex -13 5.9 -3.4
vertex -13 5.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 16.5 5.9 -3.4
vertex -13 5.5 -3.4
vertex 16.5 5.5 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.8 -0.1 -3.4
vertex 6 -28.9 -3.4
vertex 15.5 -35.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.8 -0.1 -3.4
vertex 16.5 5.5 -3.4
vertex 6 -28.9 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 24.5 1.6 -3.4
vertex 16.5 5.5 -3.4
vertex 25.8 -0.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.8 -0.8 -3.4
vertex 25.8 -0.1 -3.4
vertex 15.5 -35.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 24.5 3.7 -3.4
vertex 16.5 5.5 -3.4
vertex 24.5 1.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.6 -8.4 -3.4
vertex 27.8 -0.8 -3.4
vertex 15.5 -35.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.8 -20.5 -3.4
vertex 42 -46.6 -3.4
vertex 49.8 -71.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.8 -20.5 -3.4
vertex 37.6 -8.4 -3.4
vertex 15.5 -35.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.8 -20.5 -3.4
vertex 15.5 -35.6 -3.4
vertex 42 -46.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.8 -0.1 -3.4
vertex 27.8 -0.8 -3.4
vertex 37.6 -8.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 33.3 5.5 -3.4
vertex 29.9 5.5 -3.4
vertex 31.1 3.7 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.6 1.2 -3.4
vertex 29.8 -0.1 -3.4
vertex 37.6 -8.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.6 1.2 -3.4
vertex 31.1 1.6 -3.4
vertex 29.8 -0.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.5 4.9 -3.4
vertex 33.3 5.5 -3.4
vertex 31.1 3.7 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35.5 4.9 -3.4
vertex 31.1 3.7 -3.4
vertex 31.1 1.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.1 3.3 -3.4
vertex 31.1 1.6 -3.4
vertex 37.6 1.2 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37.1 3.3 -3.4
vertex 35.5 4.9 -3.4
vertex 31.1 1.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.9 -78.5 -3.4
vertex 45.2 -78.5 -3.4
vertex 43.7 -74.6 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25.7 5.5 -3.4
vertex 16.5 5.5 -3.4
vertex 24.5 3.7 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13 5.5 -3.4
vertex -25.4 5.5 -3.4
vertex -24.2 3.7 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -6.7 -52.3 -3.4
vertex -15.9 -55 -3.4
vertex -8.6 -62.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.4 -55.4 -3.4
vertex -8.6 -62.8 -3.4
vertex 1.9 -65.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.4 -55.4 -3.4
vertex -6.7 -52.3 -3.4
vertex -8.6 -62.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -8.3 -47.4 -3.4
vertex -17.3 -44.4 -3.4
vertex -15.9 -55 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -8.3 -47.4 -3.4
vertex -15.9 -55 -3.4
vertex -6.7 -52.3 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.8 -55.4 -3.4
vertex -2.4 -55.4 -3.4
vertex 1.9 -65.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.7 -60.9 -3.4
vertex 2.8 -55.4 -3.4
vertex 1.9 -65.1 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -6.7 -42.4 -3.4
vertex -17.3 -44.4 -3.4
vertex -8.3 -47.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.2 -60 -3.4
vertex 2.8 -55.4 -3.4
vertex 11.7 -60.9 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12.5 -34.8 -3.4
vertex -17.3 -44.4 -3.4
vertex -6.7 -42.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.1 -52.3 -3.4
vertex 12.2 -60 -3.4
vertex 13 -59.2 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.1 -52.3 -3.4
vertex 2.8 -55.4 -3.4
vertex 12.2 -60 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.9 -58.7 -3.4
vertex 7.1 -52.3 -3.4
vertex 13 -59.2 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.4 -39.3 -3.4
vertex -12.5 -34.8 -3.4
vertex -6.7 -42.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -3 -29.8 -3.4
vertex -2.4 -39.3 -3.4
vertex 2.8 -39.3 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -3 -29.8 -3.4
vertex -12.5 -34.8 -3.4
vertex -2.4 -39.3 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.9 -48.8 -3.4
vertex 8.7 -47.4 -3.4
vertex 7.1 -52.3 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 17.9 -48.8 -3.4
vertex 7.1 -52.3 -3.4
vertex 13.9 -58.7 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.6 -31.2 -3.4
vertex 2.8 -39.3 -3.4
vertex 7.1 -42.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.6 -31.2 -3.4
vertex -3 -29.8 -3.4
vertex 2.8 -39.3 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.5 -38.3 -3.4
vertex 7.1 -42.4 -3.4
vertex 8.7 -47.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.5 -38.3 -3.4
vertex 8.7 -47.4 -3.4
vertex 17.9 -48.8 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.5 -38.3 -3.4
vertex 7.6 -31.2 -3.4
vertex 7.1 -42.4 -3.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.4 -31.9 -1.6
vertex -19.6 -30.9 -1.6
vertex -18.9 -33 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -16.6 -32.5 -1.6
vertex -18.9 -33 -1.6
vertex -17.1 -34.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -16.6 -32.5 -1.6
vertex -17.4 -31.9 -1.6
vertex -18.9 -33 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.8 -30.9 -1.6
vertex -19.6 -30.9 -1.6
vertex -17.4 -31.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.5 -32.5 -1.6
vertex -17.1 -34.2 -1.6
vertex -15 -34.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.5 -32.5 -1.6
vertex -16.6 -32.5 -1.6
vertex -17.1 -34.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.4 -29.9 -1.6
vertex -18.9 -28.8 -1.6
vertex -19.6 -30.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.4 -29.9 -1.6
vertex -19.6 -30.9 -1.6
vertex -17.8 -30.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13.2 -33 -1.6
vertex -14.7 -31.9 -1.6
vertex -15.5 -32.5 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13.2 -33 -1.6
vertex -15.5 -32.5 -1.6
vertex -15 -34.2 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -16.6 -29.3 -1.6
vertex -18.9 -28.8 -1.6
vertex -17.4 -29.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -17.1 -27.6 -1.6
vertex -18.9 -28.8 -1.6
vertex -16.6 -29.3 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12.6 -30.9 -1.6
vertex -14.4 -30.9 -1.6
vertex -14.7 -31.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12.6 -30.9 -1.6
vertex -14.7 -29.9 -1.6
vertex -14.4 -30.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12.6 -30.9 -1.6
vertex -14.7 -31.9 -1.6
vertex -13.2 -33 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 -27.6 -1.6
vertex -16.6 -29.3 -1.6
vertex -15.5 -29.3 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 -27.6 -1.6
vertex -17.1 -27.6 -1.6
vertex -16.6 -29.3 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13.2 -28.8 -1.6
vertex -15.5 -29.3 -1.6
vertex -14.7 -29.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13.2 -28.8 -1.6
vertex -14.7 -29.9 -1.6
vertex -12.6 -30.9 -1.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -13.2 -28.8 -1.6
vertex -15 -27.6 -1.6
vertex -15.5 -29.3 -1.6
endloop
endfacet
facet normal 0.16 0.99 0
outer loop
vertex 35.7 8.5 5.5
vertex 33.3 8.9 5.5
vertex 33.3 8.9 23.2
endloop
endfacet
facet normal 0.26 0.97 0.01
outer loop
vertex 35.7 8.5 5.5
vertex 33.3 8.9 23.2
vertex 37.2 7.8 23.2
endloop
endfacet
facet normal 0.45 0.89 0
outer loop
vertex 37.8 7.4 5.5
vertex 35.7 8.5 5.5
vertex 37.2 7.8 23.2
endloop
endfacet
facet normal 0.71 0.71 0.01
outer loop
vertex 39.5 5.7 5.5
vertex 37.2 7.8 23.2
vertex 40 5 23.2
endloop
endfacet
facet normal 0.97 0.26 -0.02
outer loop
vertex 39.5 5.7 5.5
vertex 40 5 23.2
vertex 41.1 1.2 23.2
endloop
endfacet
facet normal 0.7 0.71 0.01
outer loop
vertex 39.5 5.7 5.5
vertex 37.8 7.4 5.5
vertex 37.2 7.8 23.2
endloop
endfacet
facet normal 0.86 0.5 0
outer loop
vertex 40.4 4.3 -1
vertex 39.5 5.7 -1
vertex 39.5 5.7 5.5
endloop
endfacet
facet normal 0.95 0.31 0.05
outer loop
vertex 40.9 2.8 -1
vertex 40.4 4.3 -1
vertex 39.5 5.7 5.5
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex 41.1 1.2 -1
vertex 39.5 5.7 5.5
vertex 41.1 1.2 23.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 33.3 7.3 5.5
vertex 31 7.3 5.5
vertex 31 8.9 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 33.3 8.9 5.5
vertex 33.3 7.3 5.5
vertex 31 8.9 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.7 8.5 5.5
vertex 36.4 6.5 5.5
vertex 33.3 7.3 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35.7 8.5 5.5
vertex 33.3 7.3 5.5
vertex 33.3 8.9 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 37.8 7.4 5.5
vertex 36.4 6.5 5.5
vertex 35.7 8.5 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 5.7 5.5
vertex 38.6 4.2 5.5
vertex 36.4 6.5 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 5.7 5.5
vertex 39.5 1.2 5.5
vertex 38.6 4.2 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 5.7 5.5
vertex 36.4 6.5 5.5
vertex 37.8 7.4 5.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 39.5 -7.8 -1
vertex 39.5 5.7 5.5
vertex 39.5 5.7 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 39.5 -7.8 5.5
vertex 39.5 5.7 5.5
vertex 39.5 -7.8 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -19.8 -1
vertex 53.1 -19.1 -1
vertex 53.2 -24 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -19.8 -1
vertex 53.2 -24 -1
vertex 51.6 -24 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.1 -7 -1
vertex 53.1 -19.1 -1
vertex 51.6 -19.8 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 -7.8 -1
vertex 41.1 -7 -1
vertex 51.6 -19.8 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.1 1.2 -1
vertex 41.1 -7 -1
vertex 39.5 -7.8 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 40.4 4.3 -1
vertex 40.9 2.8 -1
vertex 41.1 1.2 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 5.7 -1
vertex 40.4 4.3 -1
vertex 41.1 1.2 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 5.7 -1
vertex 41.1 1.2 -1
vertex 39.5 -7.8 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 41.1 -7 23.2
vertex 41.1 0 19.5
vertex 41.1 1.2 23.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 41.1 -7 19.5
vertex 41.1 0 19.5
vertex 41.1 -7 23.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 41.1 -7 -1
vertex 41.1 0 8.5
vertex 41.1 -7 8.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 41.1 -7 -1
vertex 41.1 1.2 -1
vertex 41.1 0 8.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 41.1 1.2 -1
vertex 41.1 1.2 23.2
vertex 41.1 0 19.5
endloop
endfacet
facet normal 0.19 0.69 0.69
outer loop
vertex 36.8 7.2 24
vertex 33.3 8.9 23.2
vertex 33.3 8.1 24
endloop
endfacet
facet normal 0.19 0.69 0.69
outer loop
vertex 36.8 7.2 24
vertex 37.2 7.8 23.2
vertex 33.3 8.9 23.2
endloop
endfacet
facet normal 0.51 0.51 0.69
outer loop
vertex 39.3 4.6 24
vertex 40 5 23.2
vertex 37.2 7.8 23.2
endloop
endfacet
facet normal 0.51 0.51 0.69
outer loop
vertex 39.3 4.6 24
vertex 37.2 7.8 23.2
vertex 36.8 7.2 24
endloop
endfacet
facet normal 0.69 0.19 0.69
outer loop
vertex 40.3 1.2 24
vertex 41.1 1.2 23.2
vertex 40 5 23.2
endloop
endfacet
facet normal 0.69 0.19 0.69
outer loop
vertex 40.3 1.2 24
vertex 40 5 23.2
vertex 39.3 4.6 24
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 31 8.9 5.5
vertex 19 8.9 -1
vertex 19 8.9 23.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 31 8.9 5.5
vertex 19 8.9 23.2
vertex 33.3 8.9 23.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 33.3 8.9 5.5
vertex 31 8.9 5.5
vertex 33.3 8.9 23.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 31 8.9 -1
vertex 19 8.9 -1
vertex 31 8.9 5.5
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 46.8 -15 19.5
vertex 39.5 -7.7 22
vertex 39.5 -7.7 19.5
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 51.6 -19.8 22
vertex 39.5 -7.7 22
vertex 46.8 -15 19.5
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 46.8 -15 8.5
vertex 39.5 -7.8 5.5
vertex 39.5 -7.8 -1
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 46.8 -15 8.5
vertex 39.5 -7.7 8.5
vertex 39.5 -7.8 5.5
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 46.8 -15 8.5
vertex 51.6 -19.8 22
vertex 46.8 -15 19.5
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 51.6 -19.8 -1
vertex 46.8 -15 8.5
vertex 39.5 -7.8 -1
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 51.6 -19.8 -1
vertex 51.6 -19.8 22
vertex 46.8 -15 8.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 39.5 -7.7 22
vertex 39.5 1.2 22
vertex 39.5 0 19.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 39.5 -7.7 19.5
vertex 39.5 -7.7 22
vertex 39.5 0 19.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 39.5 1.2 5.5
vertex 39.5 0 8.5
vertex 39.5 1.2 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 39.5 -7.7 5.5
vertex 39.5 -7.7 8.5
vertex 39.5 0 8.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 39.5 -7.7 5.5
vertex 39.5 0 8.5
vertex 39.5 1.2 5.5
endloop
endfacet
facet normal -0.26 -0.97 0
outer loop
vertex 33.3 7.3 5.5
vertex 36.4 6.5 22
vertex 33.3 7.3 22
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 36.4 6.5 5.5
vertex 38.6 4.2 22
vertex 36.4 6.5 22
endloop
endfacet
facet normal -0.26 -0.97 0
outer loop
vertex 36.4 6.5 5.5
vertex 36.4 6.5 22
vertex 33.3 7.3 5.5
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 38.6 4.2 5.5
vertex 38.6 4.2 22
vertex 36.4 6.5 5.5
endloop
endfacet
facet normal -0.97 -0.26 0
outer loop
vertex 39.5 1.2 5.5
vertex 39.5 1.2 22
vertex 38.6 4.2 22
endloop
endfacet
facet normal -0.97 -0.26 0
outer loop
vertex 39.5 1.2 5.5
vertex 38.6 4.2 22
vertex 38.6 4.2 5.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 26.2 7.3 21.9
vertex 25.9 7.3 22
vertex 19 7.3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 26.5 7.3 21.7
vertex 26.2 7.3 21.9
vertex 19 7.3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 33.3 7.3 22
vertex 29.4 7.3 21.9
vertex 29.1 7.3 21.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 33.3 7.3 22
vertex 29.7 7.3 22
vertex 29.4 7.3 21.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27 7.3 3
vertex 19 7.3 22
vertex 19 7.3 -1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27 7.3 3
vertex 26.7 7.3 21.7
vertex 26.5 7.3 21.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27 7.3 3
vertex 26.5 7.3 21.7
vertex 19 7.3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 31 7.3 5.5
vertex 28.9 7.3 21.7
vertex 28.6 7.3 21.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 31 7.3 5.5
vertex 33.3 7.3 22
vertex 28.9 7.3 21.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 33.3 7.3 5.5
vertex 33.3 7.3 22
vertex 31 7.3 5.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 31 7.3 -1
vertex 28.6 7.3 3
vertex 27 7.3 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 31 7.3 -1
vertex 27 7.3 3
vertex 19 7.3 -1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 31 7.3 -1
vertex 31 7.3 5.5
vertex 28.6 7.3 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27 7.3 21.6
vertex 26.7 7.3 21.7
vertex 27 7.3 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 28.6 7.3 3
vertex 31 7.3 5.5
vertex 28.6 7.3 21.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31 7.3 5.5
vertex 31 7.3 -1
vertex 31 8.9 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31 7.3 5.5
vertex 31 8.9 -1
vertex 31 8.9 5.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -19.8 -1
vertex 51.6 -24 17
vertex 51.6 -19.8 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -24 -1
vertex 51.6 -24 17
vertex 51.6 -19.8 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -42 17
vertex 51.6 -19.8 22
vertex 51.6 -24 17
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -42 -1
vertex 51.6 -46.6 13.5
vertex 51.6 -42 17
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -46.6 -1
vertex 51.6 -46.6 13.5
vertex 51.6 -42 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -71.6 22
vertex 51.6 -19.8 22
vertex 51.6 -42 17
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -71.6 22
vertex 51.6 -42 17
vertex 51.6 -46.6 13.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -64.2 13.5
vertex 51.6 -71.7 21.9
vertex 51.6 -71.6 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -64.2 13.5
vertex 51.6 -71.9 21.9
vertex 51.6 -71.7 21.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -64.2 13.5
vertex 51.6 -72 21.8
vertex 51.6 -71.9 21.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -64.2 13.5
vertex 51.6 -72.2 21.8
vertex 51.6 -72 21.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -64.2 13.5
vertex 51.6 -71.6 22
vertex 51.6 -46.6 13.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -72.2 3
vertex 51.6 -64.2 13.5
vertex 51.6 -64.2 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -73.8 3
vertex 51.6 -74 21.8
vertex 51.6 -73.8 21.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -73.8 3
vertex 51.6 -74.7 22
vertex 51.6 -74 21.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -74.7 -1
vertex 51.6 -73.8 3
vertex 51.6 -72.2 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -74.7 -1
vertex 51.6 -72.2 3
vertex 51.6 -64.2 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -74.7 -1
vertex 51.6 -74.7 22
vertex 51.6 -73.8 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 51.6 -72.2 21.8
vertex 51.6 -64.2 13.5
vertex 51.6 -72.2 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 53.2 -24 17
vertex 51.6 -24 -1
vertex 53.2 -24 -1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 53.2 -24 17
vertex 51.6 -24 17
vertex 51.6 -24 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 53.1 -19.1 -1
vertex 53.1 -19.1 23.2
vertex 53.2 -24 17
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 53.2 -42 17
vertex 53.2 -24 17
vertex 53.1 -19.1 23.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 53.2 -24 -1
vertex 53.1 -19.1 -1
vertex 53.2 -24 17
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 53.2 -42 -1
vertex 53.2 -42 17
vertex 53.2 -46.6 13.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 53.2 -46.6 -1
vertex 53.2 -42 -1
vertex 53.2 -46.6 13.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 53.2 -64.2 13.5
vertex 53.2 -46.6 13.5
vertex 53.2 -42 17
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 53.2 -75.4 23.2
vertex 53.2 -42 17
vertex 53.1 -19.1 23.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 53.2 -75.4 23.2
vertex 53.2 -64.2 13.5
vertex 53.2 -42 17
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 53.2 -75.4 -1
vertex 53.2 -64.2 -1
vertex 53.2 -64.2 13.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 53.2 -75.4 -1
vertex 53.2 -64.2 13.5
vertex 53.2 -75.4 23.2
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 49 -15 19.5
vertex 41.1 -7 19.5
vertex 41.1 -7 23.2
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 53.1 -19.1 23.2
vertex 49 -15 19.5
vertex 41.1 -7 23.2
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 49 -15 8.5
vertex 41.1 -7 -1
vertex 41.1 -7 8.5
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 49 -15 8.5
vertex 49 -15 19.5
vertex 53.1 -19.1 23.2
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 53.1 -19.1 -1
vertex 41.1 -7 -1
vertex 49 -15 8.5
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 53.1 -19.1 -1
vertex 49 -15 8.5
vertex 53.1 -19.1 23.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.1 -7 8.5
vertex 39.5 -7.7 8.5
vertex 46.8 -15 8.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.1 -7 8.5
vertex 46.8 -15 8.5
vertex 49 -15 8.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 39.5 0 8.5
vertex 39.5 -7.7 8.5
vertex 41.1 -7 8.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.1 0 8.5
vertex 39.5 0 8.5
vertex 41.1 -7 8.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 41.1 0 19.5
vertex 39.5 0 8.5
vertex 41.1 0 8.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 41.1 0 19.5
vertex 39.5 0 19.5
vertex 39.5 0 8.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.1 -7 19.5
vertex 46.8 -15 19.5
vertex 39.5 -7.7 19.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.1 -7 19.5
vertex 49 -15 19.5
vertex 46.8 -15 19.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 0 19.5
vertex 41.1 -7 19.5
vertex 39.5 -7.7 19.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.1 0 19.5
vertex 41.1 -7 19.5
vertex 39.5 0 19.5
endloop
endfacet
facet normal 0.71 0 0.71
outer loop
vertex 41.1 -7 23.2
vertex 41.1 1.2 23.2
vertex 40.3 1.2 24
endloop
endfacet
facet normal 0.71 0 0.71
outer loop
vertex 40.3 -7.3 24
vertex 41.1 -7 23.2
vertex 40.3 1.2 24
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex 33.3 8.1 24
vertex 19 8.9 23.2
vertex 19 8.1 24
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex 33.3 8.1 24
vertex 33.3 8.9 23.2
vertex 19 8.9 23.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19.6 -61.5 24
vertex 46.3 -81.1 24
vertex 52.4 -75 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.6 -70.2 24
vertex 46.3 -81.1 24
vertex 19.6 -61.5 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 52.4 -19.4 24
vertex 37 -38 24
vertex 52.4 -75 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 24.2 -47.4 24
vertex 37 -38 24
vertex 35 -38 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 24.2 -47.4 24
vertex 19.6 -61.5 24
vertex 52.4 -75 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 24.2 -47.4 24
vertex 52.4 -75 24
vertex 37 -38 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32 -38 24
vertex 24.2 -47.4 24
vertex 35 -38 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30 -38 24
vertex 24.2 -47.4 24
vertex 32 -38 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27 -38 24
vertex 24.2 -47.4 24
vertex 30 -38 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25 -38 24
vertex 24.2 -47.4 24
vertex 27 -38 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -7.2 -70.2 24
vertex 46.3 -81.1 24
vertex 7.6 -70.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 37 -20 24
vertex 37 -38 24
vertex 52.4 -19.4 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 -20 24
vertex 32 -38 24
vertex 35 -38 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19.6 -33.2 24
vertex 24.2 -47.4 24
vertex 25 -38 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32 -20 24
vertex 32 -38 24
vertex 35 -20 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 40.3 -7.3 24
vertex 37 -20 24
vertex 52.4 -19.4 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 40.3 -7.3 24
vertex 32 -20 24
vertex 35 -20 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 40.3 -7.3 24
vertex 35 -20 24
vertex 37 -20 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 40.3 -7.3 24
vertex 30 -20 24
vertex 32 -20 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27 -20 24
vertex 27 -38 24
vertex 30 -38 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27 -20 24
vertex 30 -20 24
vertex 40.3 -7.3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27 -20 24
vertex 30 -38 24
vertex 30 -20 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -46 -81.1 24
vertex 46.3 -81.1 24
vertex -7.2 -70.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -46 -81.1 24
vertex -7.2 -70.2 24
vertex -19.2 -61.5 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.6 -24.5 24
vertex 19.6 -33.2 24
vertex 25 -20 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 36.8 7.2 24
vertex 40.3 1.2 24
vertex 39.3 4.6 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 33.3 8.1 24
vertex 40.3 1.2 24
vertex 36.8 7.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -52.1 -75 24
vertex -19.2 -61.5 24
vertex -23.8 -47.4 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -52.1 -75 24
vertex -46 -81.1 24
vertex -19.2 -61.5 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7 -14 24
vertex 7.6 -24.5 24
vertex 25 -20 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5 -14 24
vertex 7.6 -24.5 24
vertex 7 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19 2.2 24
vertex 27 -20 24
vertex 40.3 -7.3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19 2.2 24
vertex 40.3 -7.3 24
vertex 40.3 1.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19 2.2 24
vertex 40.3 1.2 24
vertex 33.3 8.1 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19 2.2 24
vertex 7 -14 24
vertex 25 -20 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19 2.2 24
vertex 25 -20 24
vertex 27 -20 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2 -14 24
vertex 7.6 -24.5 24
vertex 5 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0 -14 24
vertex -7.2 -24.5 24
vertex 7.6 -24.5 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0 -14 24
vertex 7.6 -24.5 24
vertex 2 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -3 -14 24
vertex -7.2 -24.5 24
vertex 0 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 19 8.1 24
vertex 19 2.2 24
vertex 33.3 8.1 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7 -3 24
vertex 7 -14 24
vertex 19 2.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -5 -14 24
vertex -7.2 -24.5 24
vertex -3 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -8 -14 24
vertex -7.2 -24.5 24
vertex -5 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2 -3 24
vertex 5 -14 24
vertex 5 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2 -3 24
vertex 2 -14 24
vertex 5 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -10 -14 24
vertex -7.2 -24.5 24
vertex -8 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.5 -29.7 24
vertex -19.2 -33.2 24
vertex -27.3 -28 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.5 -29.7 24
vertex -23.8 -47.4 24
vertex -19.2 -33.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -3 -3 24
vertex 0 -14 24
vertex 0 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -3 -3 24
vertex -3 -14 24
vertex 0 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -26.4 -25.4 24
vertex -27.3 -28 24
vertex -19.2 -33.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.3 -29.7 24
vertex -23.8 -47.4 24
vertex -29.5 -29.7 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.5 -19 24
vertex -7.2 -24.5 24
vertex -10 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.5 -19 24
vertex -19.2 -33.2 24
vertex -7.2 -24.5 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.5 -19 24
vertex -26.4 -25.4 24
vertex -19.2 -33.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.3 -22.8 24
vertex -26.4 -25.4 24
vertex -23.5 -19 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -8 -3 24
vertex -5 -14 24
vertex -5 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -8 -3 24
vertex -8 -14 24
vertex -5 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.5 -28 24
vertex -52.1 -75 24
vertex -23.8 -47.4 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.5 -28 24
vertex -23.8 -47.4 24
vertex -32.3 -29.7 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.5 -21.1 24
vertex -27.3 -22.8 24
vertex -23.5 -19 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.5 -9.2 24
vertex -10 -14 24
vertex -10 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.5 -9.2 24
vertex -23.5 -19 24
vertex -10 -14 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 2.2 24
vertex -23.5 -9.2 24
vertex -10 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 2.2 24
vertex -10 -3 24
vertex -8 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -41 -19 24
vertex -35.4 -25.4 24
vertex -34.5 -22.8 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -41 -19 24
vertex -34.5 -22.8 24
vertex -32.3 -21.1 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -52.1 -19.4 24
vertex -34.5 -28 24
vertex -35.4 -25.4 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -52.1 -19.4 24
vertex -41 -19 24
vertex -41 -9.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -52.1 -19.4 24
vertex -35.4 -25.4 24
vertex -41 -19 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -52.1 -19.4 24
vertex -52.1 -75 24
vertex -34.5 -28 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 8.1 24
vertex -15 2.2 24
vertex -15 8.1 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33 8.1 24
vertex -23.5 -9.2 24
vertex -15 2.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -40 1.2 24
vertex -40 -7.3 24
vertex -23.5 -9.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -40 1.2 24
vertex -23.5 -9.2 24
vertex -33 8.1 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -39 4.6 24
vertex -40 1.2 24
vertex -33 8.1 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -36.5 7.2 24
vertex -39 4.6 24
vertex -33 8.1 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -52.1 -19.4 24
vertex -41 -9.2 24
vertex -40 -7.3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 2.2 24
vertex 7 -3 24
vertex 19 2.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 2.2 24
vertex 5 -3 24
vertex 7 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 2.2 24
vertex 2 -3 24
vertex 5 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 2.2 24
vertex 0 -3 24
vertex 2 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 2.2 24
vertex -3 -3 24
vertex 0 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 2.2 24
vertex -5 -3 24
vertex -3 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15 2.2 24
vertex -8 -3 24
vertex -5 -3 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25 -20 24
vertex 19.6 -33.2 24
vertex 25 -38 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.5 -9.2 24
vertex -40 -7.3 24
vertex -41 -9.2 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -41 -19 24
vertex -29.5 -21.1 24
vertex -23.5 -19 24
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -41 -19 24
vertex -32.3 -21.1 24
vertex -29.5 -21.1 24
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 19 7.3 22
vertex 19 8.9 -1
vertex 19 7.3 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 19 7.3 22
vertex 19 8.9 23.2
vertex 19 8.9 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 19 8.1 24
vertex 19 8.9 23.2
vertex 19 7.3 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 19 2.2 24
vertex 19 7.3 22
vertex 19 2.2 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 19 2.2 24
vertex 19 8.1 24
vertex 19 7.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19 8.9 -1
vertex 31 8.9 -1
vertex 31 7.3 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19 8.9 -1
vertex 31 7.3 -1
vertex 19 7.3 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.7 -77.8 22
vertex 48.6 -77.6 22
vertex 46 -80.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.2 -76.4 22
vertex 45.7 -77.8 22
vertex 46 -80.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19.6 -61.5 22
vertex 44.3 -68.7 22
vertex 42.3 -70.8 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19.6 -61.5 22
vertex 42.3 -70.8 22
vertex 41.9 -73.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.6 -70.2 22
vertex 43.2 -76.4 22
vertex 46 -80.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.6 -70.2 22
vertex 19.6 -61.5 22
vertex 41.9 -73.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.6 -70.2 22
vertex 41.9 -73.7 22
vertex 43.2 -76.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 37 -38 22
vertex 49.9 -69.2 22
vertex 47.2 -68.1 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 37 -38 22
vertex 47.2 -68.1 22
vertex 44.3 -68.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 24.2 -47.4 22
vertex 37 -38 22
vertex 44.3 -68.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 24.2 -47.4 22
vertex 44.3 -68.7 22
vertex 19.6 -61.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 24.2 -47.4 22
vertex 35 -38 22
vertex 37 -38 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -19.8 22
vertex 51.6 -71.6 22
vertex 49.9 -69.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -19.8 22
vertex 49.9 -69.2 22
vertex 37 -38 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 32 -38 22
vertex 35 -38 22
vertex 24.2 -47.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 30 -38 22
vertex 32 -38 22
vertex 24.2 -47.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27 -38 22
vertex 30 -38 22
vertex 24.2 -47.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 25 -38 22
vertex 27 -38 22
vertex 24.2 -47.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -7.2 -70.2 22
vertex 7.6 -70.2 22
vertex 46 -80.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 37 -20 22
vertex 51.6 -19.8 22
vertex 37 -38 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 35 -20 22
vertex 35 -38 22
vertex 32 -38 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19.6 -33.2 22
vertex 25 -38 22
vertex 24.2 -47.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 32 -20 22
vertex 35 -20 22
vertex 32 -38 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 -7.7 22
vertex 51.6 -19.8 22
vertex 37 -20 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 -7.7 22
vertex 35 -20 22
vertex 32 -20 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 -7.7 22
vertex 37 -20 22
vertex 35 -20 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.5 -7.7 22
vertex 32 -20 22
vertex 30 -20 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27 -20 22
vertex 30 -38 22
vertex 27 -38 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27 -20 22
vertex 30 -20 22
vertex 30 -38 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.7 -80.3 22
vertex -7.2 -70.2 22
vertex 46 -80.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -42.9 -76.4 22
vertex -7.2 -70.2 22
vertex -45.7 -80.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -77.8 22
vertex -42.9 -76.4 22
vertex -45.7 -80.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.6 -24.5 22
vertex 25 -20 22
vertex 19.6 -33.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -41.6 -73.7 22
vertex -19.2 -61.5 22
vertex -7.2 -70.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -41.6 -73.7 22
vertex -7.2 -70.2 22
vertex -42.9 -76.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31.7 -0.3 22
vertex 39.5 1.2 22
vertex 39.5 -7.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.3 -2 22
vertex 39.5 -7.7 22
vertex 30 -20 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.3 -2 22
vertex 30 -20 22
vertex 27 -20 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.3 -2 22
vertex 31.7 -0.3 22
vertex 39.5 -7.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 32.7 2.5 22
vertex 38.6 4.2 22
vertex 39.5 1.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 32.7 2.5 22
vertex 39.5 1.2 22
vertex 31.7 -0.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 36.4 6.5 22
vertex 38.6 4.2 22
vertex 32.7 2.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -48.3 -77.6 22
vertex -45.4 -77.8 22
vertex -45.7 -80.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -42 -70.8 22
vertex -19.2 -61.5 22
vertex -41.6 -73.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.3 -2 22
vertex 29.3 -2 22
vertex 27 -20 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.3 -2 22
vertex 27 -20 22
vertex 25 -20 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 32 5.4 22
vertex 36.4 6.5 22
vertex 32.7 2.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 33.3 7.3 22
vertex 36.4 6.5 22
vertex 32 5.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -44 -68.7 22
vertex -19.2 -61.5 22
vertex -42 -70.8 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 23.9 -0.3 22
vertex 26.3 -2 22
vertex 25 -20 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -23.8 -47.4 22
vertex -19.2 -61.5 22
vertex -44 -68.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.7 7.3 22
vertex 33.3 7.3 22
vertex 32 5.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -46.9 -68.1 22
vertex -23.8 -47.4 22
vertex -44 -68.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7 -14 22
vertex 25 -20 22
vertex 7.6 -24.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7 -14 22
vertex 23.9 -0.3 22
vertex 25 -20 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 5 -14 22
vertex 7 -14 22
vertex 7.6 -24.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19 2.2 22
vertex 23.9 -0.3 22
vertex 7 -14 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19 2.2 22
vertex 23.6 5.4 22
vertex 22.9 2.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19 2.2 22
vertex 22.9 2.5 22
vertex 23.9 -0.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 2 -14 22
vertex 5 -14 22
vertex 7.6 -24.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 0 -14 22
vertex 2 -14 22
vertex 7.6 -24.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 0 -14 22
vertex 7.6 -24.5 22
vertex -7.2 -24.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19 7.3 22
vertex 25.9 7.3 22
vertex 23.6 5.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19 7.3 22
vertex 23.6 5.4 22
vertex 19 2.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -3 -14 22
vertex 0 -14 22
vertex -7.2 -24.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7 -3 22
vertex 19 2.2 22
vertex 7 -14 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -5 -14 22
vertex -3 -14 22
vertex -7.2 -24.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -8 -14 22
vertex -5 -14 22
vertex -7.2 -24.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 2 -3 22
vertex 5 -14 22
vertex 2 -14 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 2 -3 22
vertex 5 -3 22
vertex 5 -14 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -10 -14 22
vertex -8 -14 22
vertex -7.2 -24.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -29.5 -29.7 22
vertex -27.3 -28 22
vertex -19.2 -33.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -29.5 -29.7 22
vertex -19.2 -33.2 22
vertex -23.8 -47.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -3 -3 22
vertex 0 -14 22
vertex -3 -14 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -3 -3 22
vertex 0 -3 22
vertex 0 -14 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.4 -25.4 22
vertex -19.2 -33.2 22
vertex -27.3 -28 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -32.3 -29.7 22
vertex -23.8 -47.4 22
vertex -46.9 -68.1 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -32.3 -29.7 22
vertex -29.5 -29.7 22
vertex -23.8 -47.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -23.5 -19 22
vertex -10 -14 22
vertex -7.2 -24.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -23.5 -19 22
vertex -19.2 -33.2 22
vertex -26.4 -25.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -23.5 -19 22
vertex -7.2 -24.5 22
vertex -19.2 -33.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27.3 -22.8 22
vertex -23.5 -19 22
vertex -26.4 -25.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -8 -3 22
vertex -5 -3 22
vertex -5 -14 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -8 -3 22
vertex -5 -14 22
vertex -8 -14 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -34.5 -28 22
vertex -32.3 -29.7 22
vertex -46.9 -68.1 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -29.5 -21.1 22
vertex -23.5 -19 22
vertex -27.3 -22.8 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -23.5 -9.2 22
vertex -10 -3 22
vertex -10 -14 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -23.5 -9.2 22
vertex -10 -14 22
vertex -23.5 -19 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15 2.2 22
vertex -8 -3 22
vertex -10 -3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15 2.2 22
vertex -10 -3 22
vertex -23.5 -9.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -41 -19 22
vertex -34.5 -22.8 22
vertex -35.4 -25.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -41 -19 22
vertex -32.3 -21.1 22
vertex -34.5 -22.8 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -23.6 -0.3 22
vertex -15 2.2 22
vertex -23.5 -9.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26 -2 22
vertex -23.6 -0.3 22
vertex -23.5 -9.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -22.6 2.5 22
vertex -15 7.3 22
vertex -15 2.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -22.6 2.5 22
vertex -15 2.2 22
vertex -23.6 -0.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -29 -2 22
vertex -26 -2 22
vertex -23.5 -9.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -23.3 5.4 22
vertex -15 7.3 22
vertex -22.6 2.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -39.1 -7.7 22
vertex -29 -2 22
vertex -23.5 -9.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -39.1 -7.7 22
vertex -31.4 -0.3 22
vertex -29 -2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.2 -19.8 22
vertex -46.9 -68.1 22
vertex -49.6 -69.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.2 -19.8 22
vertex -49.6 -69.2 22
vertex -51.2 -71.6 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.2 -19.8 22
vertex -34.5 -28 22
vertex -46.9 -68.1 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.2 -19.8 22
vertex -41 -19 22
vertex -35.4 -25.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.2 -19.8 22
vertex -35.4 -25.4 22
vertex -34.5 -28 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -41 -9.5 22
vertex -41 -19 22
vertex -51.2 -19.8 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -25.6 7.3 22
vertex -15 7.3 22
vertex -23.3 5.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 7.3 22
vertex -29.4 7.3 22
vertex -31.7 5.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -39.1 1.2 22
vertex -31.4 -0.3 22
vertex -39.1 -7.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -39.1 1.2 22
vertex -32.4 2.5 22
vertex -31.4 -0.3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.1 6.5 22
vertex -31.7 5.4 22
vertex -32.4 2.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.1 6.5 22
vertex -33 7.3 22
vertex -31.7 5.4 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.3 4.2 22
vertex -32.4 2.5 22
vertex -39.1 1.2 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -38.3 4.2 22
vertex -36.1 6.5 22
vertex -32.4 2.5 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15 2.2 22
vertex 19 2.2 22
vertex 7 -3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15 2.2 22
vertex 7 -3 22
vertex 5 -3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15 2.2 22
vertex 5 -3 22
vertex 2 -3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15 2.2 22
vertex 2 -3 22
vertex 0 -3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15 2.2 22
vertex 0 -3 22
vertex -3 -3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15 2.2 22
vertex -3 -3 22
vertex -5 -3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -15 2.2 22
vertex -5 -3 22
vertex -8 -3 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -41 -19 22
vertex -23.5 -19 22
vertex -29.5 -21.1 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -41 -19 22
vertex -29.5 -21.1 22
vertex -32.3 -21.1 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -23.5 -9.2 22
vertex -40.7 -9.2 22
vertex -39.1 -7.7 22
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 25 -20 22
vertex 25 -38 22
vertex 19.6 -33.2 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 49 -15 19.5
vertex 49 -15 8.5
vertex 46.8 -15 8.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 49 -15 19.5
vertex 46.8 -15 8.5
vertex 46.8 -15 19.5
endloop
endfacet
facet normal -0.18 0.79 -0.59
outer loop
vertex 26.5 7.3 21.7
vertex 27 7 21.1
vertex 27 6.7 20.7
endloop
endfacet
facet normal -0.44 0.72 -0.54
outer loop
vertex 25.1 5 20
vertex 27 6.7 20.7
vertex 27 6.1 20
endloop
endfacet
facet normal -0.25 0.76 -0.6
outer loop
vertex 26.2 7.3 21.9
vertex 26.5 7.3 21.7
vertex 27 6.7 20.7
endloop
endfacet
facet normal -0.36 0.68 -0.64
outer loop
vertex 26.2 7.3 21.9
vertex 27 6.7 20.7
vertex 25.1 5 20
endloop
endfacet
facet normal -0.32 0.68 -0.66
outer loop
vertex 25.9 7.3 22
vertex 26.2 7.3 21.9
vertex 25.1 5 20
endloop
endfacet
facet normal -0.74 0.29 -0.61
outer loop
vertex 23.6 5.4 22
vertex 25.1 5 20
vertex 24.3 2.9 20
endloop
endfacet
facet normal -0.54 0.65 -0.54
outer loop
vertex 23.6 5.4 22
vertex 25.9 7.3 22
vertex 25.1 5 20
endloop
endfacet
facet normal 0.62 0.49 -0.6
outer loop
vertex 32 5.4 22
vertex 31 4.2 20
vertex 30 5.4 20
endloop
endfacet
facet normal 0.81 0.22 -0.54
outer loop
vertex 32 5.4 22
vertex 32.7 2.5 22
vertex 31 4.2 20
endloop
endfacet
facet normal 0.36 0.75 -0.56
outer loop
vertex 28.6 6.7 20.7
vertex 30 5.4 20
vertex 28.6 6.1 20
endloop
endfacet
facet normal 0.55 0.65 -0.52
outer loop
vertex 29.7 7.3 22
vertex 32 5.4 22
vertex 30 5.4 20
endloop
endfacet
facet normal 0.31 0.72 -0.62
outer loop
vertex 29.4 7.3 21.9
vertex 30 5.4 20
vertex 28.6 6.7 20.7
endloop
endfacet
facet normal 0.31 0.72 -0.62
outer loop
vertex 29.4 7.3 21.9
vertex 29.7 7.3 22
vertex 30 5.4 20
endloop
endfacet
facet normal 0.18 0.79 -0.59
outer loop
vertex 29.1 7.3 21.7
vertex 28.6 6.7 20.7
vertex 28.6 7 21.1
endloop
endfacet
facet normal 0.25 0.76 -0.6
outer loop
vertex 29.1 7.3 21.7
vertex 29.4 7.3 21.9
vertex 28.6 6.7 20.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 28.6 6.1 20
vertex 28.6 6.1 3
vertex 28.6 7.3 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 28.6 6.7 20.7
vertex 28.6 6.1 20
vertex 28.6 7.3 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 28.6 7 21.1
vertex 28.6 6.7 20.7
vertex 28.6 7.3 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 28.6 7.3 21.6
vertex 28.6 7 21.1
vertex 28.6 7.3 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27 7.3 3
vertex 27.5 6.2 3
vertex 27 6.1 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27 7.3 3
vertex 28.1 6.2 3
vertex 27.5 6.2 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.6 7.3 3
vertex 28.6 6.1 3
vertex 28.1 6.2 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.6 7.3 3
vertex 28.1 6.2 3
vertex 27 7.3 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27 6.1 20
vertex 27 7.3 3
vertex 27 6.1 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27 6.7 20.7
vertex 27 7.3 3
vertex 27 6.1 20
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27 7 21.1
vertex 27 7.3 3
vertex 27 6.7 20.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27 7.3 21.6
vertex 27 7.3 3
vertex 27 7 21.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53.2 -24 17
vertex 51.6 -42 17
vertex 51.6 -24 17
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53.2 -24 17
vertex 53.2 -42 17
vertex 51.6 -42 17
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 53.2 -42 17
vertex 53.2 -42 -1
vertex 51.6 -42 -1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 53.2 -42 17
vertex 51.6 -42 -1
vertex 51.6 -42 17
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -42 -1
vertex 53.2 -42 -1
vertex 53.2 -46.6 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -42 -1
vertex 53.2 -46.6 -1
vertex 51.6 -46.6 -1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 53.2 -46.6 13.5
vertex 51.6 -46.6 -1
vertex 53.2 -46.6 -1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 53.2 -46.6 13.5
vertex 51.6 -46.6 13.5
vertex 51.6 -46.6 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53.2 -46.6 13.5
vertex 51.6 -64.2 13.5
vertex 51.6 -46.6 13.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53.2 -46.6 13.5
vertex 53.2 -64.2 13.5
vertex 51.6 -64.2 13.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 53.2 -64.2 13.5
vertex 53.2 -64.2 -1
vertex 51.6 -64.2 -1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 53.2 -64.2 13.5
vertex 51.6 -64.2 -1
vertex 51.6 -64.2 13.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -74.7 -1
vertex 53.2 -75.4 -1
vertex 46.6 -81.9 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 46 -80.3 -1
vertex 51.6 -74.7 -1
vertex 46.6 -81.9 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.5 -81.9 -1
vertex 46 -80.3 -1
vertex 46.6 -81.9 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.5 -80.3 -1
vertex 46 -80.3 -1
vertex 41.5 -81.9 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53.2 -64.2 -1
vertex 53.2 -75.4 -1
vertex 51.6 -74.7 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -64.2 -1
vertex 53.2 -64.2 -1
vertex 51.6 -74.7 -1
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex 46 -80.3 22
vertex 48.6 -77.6 22
vertex 49.4 -76.8 21.6
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex 51.6 -74.7 -1
vertex 49.4 -76.8 21.6
vertex 50.2 -76.1 21.5
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex 51.6 -74.7 -1
vertex 50.2 -76.1 21.5
vertex 51.6 -74.7 22
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex 46 -80.3 -1
vertex 49.4 -76.8 21.6
vertex 51.6 -74.7 -1
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex 46 -80.3 -1
vertex 46 -80.3 22
vertex 49.4 -76.8 21.6
endloop
endfacet
facet normal 0.8 0.15 -0.59
outer loop
vertex 51.6 -72 21.8
vertex 51.6 -72.2 21.8
vertex 50.8 -72.2 20.8
endloop
endfacet
facet normal 0.78 0.2 -0.59
outer loop
vertex 51.6 -71.7 21.9
vertex 51.6 -71.9 21.9
vertex 50.8 -72.2 20.8
endloop
endfacet
facet normal 0.72 0.44 -0.54
outer loop
vertex 49 -70.3 20
vertex 50.5 -72.2 20.4
vertex 50.2 -72.2 20
endloop
endfacet
facet normal 0.72 0.45 -0.53
outer loop
vertex 49 -70.3 20
vertex 50.8 -72.2 20.8
vertex 50.5 -72.2 20.4
endloop
endfacet
facet normal 0.71 0.43 -0.56
outer loop
vertex 49.9 -69.2 22
vertex 50.8 -72.2 20.8
vertex 49 -70.3 20
endloop
endfacet
facet normal 0.65 0.43 -0.63
outer loop
vertex 49.9 -69.2 22
vertex 51.6 -71.6 22
vertex 50.8 -72.2 20.8
endloop
endfacet
facet normal 0.54 -0.61 -0.58
outer loop
vertex 50.2 -76.1 21.5
vertex 49.4 -76.8 21.6
vertex 49 -75.7 20
endloop
endfacet
facet normal 0.72 -0.44 -0.54
outer loop
vertex 50.5 -73.8 20.4
vertex 49 -75.7 20
vertex 50.2 -73.8 20
endloop
endfacet
facet normal 0.67 -0.39 -0.63
outer loop
vertex 50.5 -73.8 20.4
vertex 50.2 -76.1 21.5
vertex 49 -75.7 20
endloop
endfacet
facet normal 0.75 -0.37 -0.55
outer loop
vertex 50.8 -73.8 20.8
vertex 50.2 -76.1 21.5
vertex 50.5 -73.8 20.4
endloop
endfacet
facet normal 0.66 -0.37 -0.65
outer loop
vertex 51.4 -74.8 22
vertex 50.2 -76.1 21.5
vertex 50.8 -73.8 20.8
endloop
endfacet
facet normal 0.76 -0.24 -0.6
outer loop
vertex 51.6 -74.3 21.9
vertex 51.5 -74.7 22
vertex 50.8 -73.8 20.8
endloop
endfacet
facet normal 0.78 -0.2 -0.59
outer loop
vertex 51.6 -74.1 21.9
vertex 51.6 -74.3 21.9
vertex 50.8 -73.8 20.8
endloop
endfacet
facet normal 0.8 -0.15 -0.59
outer loop
vertex 51.6 -73.8 21.8
vertex 51.6 -74 21.8
vertex 50.8 -73.8 20.8
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 50.2 -73.8 20
vertex 50.2 -73.8 3
vertex 51.6 -73.8 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 51.6 -73.8 21.8
vertex 50.8 -73.8 20.8
vertex 51.6 -73.8 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 50.8 -73.8 20.8
vertex 50.5 -73.8 20.4
vertex 51.6 -73.8 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 50.5 -73.8 20.4
vertex 50.2 -73.8 20
vertex 51.6 -73.8 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -73.8 3
vertex 50.3 -73.3 3
vertex 50.3 -73 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -73.8 3
vertex 50.3 -73.5 3
vertex 50.3 -73.3 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -73.8 3
vertex 50.2 -73.8 3
vertex 50.3 -73.5 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -72.2 3
vertex 50.3 -72.5 3
vertex 50.2 -72.2 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -72.2 3
vertex 50.3 -72.7 3
vertex 50.3 -72.5 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -72.2 3
vertex 50.3 -73 3
vertex 50.3 -72.7 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.6 -72.2 3
vertex 51.6 -73.8 3
vertex 50.3 -73 3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 50.2 -72.2 20
vertex 51.6 -72.2 3
vertex 50.2 -72.2 3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 51.6 -72.2 21.8
vertex 51.6 -72.2 3
vertex 50.8 -72.2 20.8
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 50.8 -72.2 20.8
vertex 51.6 -72.2 3
vertex 50.5 -72.2 20.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 50.5 -72.2 20.4
vertex 51.6 -72.2 3
vertex 50.2 -72.2 20
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex 46.6 -81.9 -1
vertex 53.2 -75.4 -1
vertex 53.2 -75.4 23.2
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex 46.6 -81.9 -1
vertex 53.2 -75.4 23.2
vertex 46.6 -81.9 23.2
endloop
endfacet
facet normal 0.71 0 0.71
outer loop
vertex 52.4 -75 24
vertex 53.1 -19.1 23.2
vertex 52.4 -19.4 24
endloop
endfacet
facet normal 0.71 0 0.71
outer loop
vertex 52.4 -75 24
vertex 53.2 -75.4 23.2
vertex 53.1 -19.1 23.2
endloop
endfacet
facet normal 0.5 0.5 0.71
outer loop
vertex 52.4 -19.4 24
vertex 41.1 -7 23.2
vertex 40.3 -7.3 24
endloop
endfacet
facet normal 0.5 0.5 0.71
outer loop
vertex 52.4 -19.4 24
vertex 53.1 -19.1 23.2
vertex 41.1 -7 23.2
endloop
endfacet
facet normal -0.5 0.5 0.71
outer loop
vertex -40.8 -7 23.2
vertex -52.9 -19.1 23.2
vertex -52.1 -19.4 24
endloop
endfacet
facet normal -0.5 0.5 0.71
outer loop
vertex -40 -7.3 24
vertex -40.8 -7 23.2
vertex -52.1 -19.4 24
endloop
endfacet
facet normal -0.71 0 0.71
outer loop
vertex -52.1 -19.4 24
vertex -52.9 -75.4 23.2
vertex -52.1 -75 24
endloop
endfacet
facet normal -0.71 0 0.71
outer loop
vertex -52.1 -19.4 24
vertex -52.9 -19.1 23.2
vertex -52.9 -75.4 23.2
endloop
endfacet
facet normal -0.71 0 0.71
outer loop
vertex -40 1.2 24
vertex -40.8 -7 23.2
vertex -40 -7.3 24
endloop
endfacet
facet normal -0.71 0 0.71
outer loop
vertex -40 1.2 24
vertex -40.8 1.2 23.2
vertex -40.8 -7 23.2
endloop
endfacet
facet normal -0.5 -0.5 0.71
outer loop
vertex -52.1 -75 24
vertex -46.3 -81.9 23.2
vertex -46 -81.1 24
endloop
endfacet
facet normal -0.5 -0.5 0.71
outer loop
vertex -52.1 -75 24
vertex -52.9 -75.4 23.2
vertex -46.3 -81.9 23.2
endloop
endfacet
facet normal -0.69 0.19 0.69
outer loop
vertex -39 4.6 24
vertex -40.8 1.2 23.2
vertex -40 1.2 24
endloop
endfacet
facet normal -0.69 0.19 0.69
outer loop
vertex -39 4.6 24
vertex -39.7 5 23.2
vertex -40.8 1.2 23.2
endloop
endfacet
facet normal -0.51 0.51 0.69
outer loop
vertex -36.5 7.2 24
vertex -36.9 7.8 23.2
vertex -39.7 5 23.2
endloop
endfacet
facet normal -0.51 0.51 0.69
outer loop
vertex -36.5 7.2 24
vertex -39.7 5 23.2
vertex -39 4.6 24
endloop
endfacet
facet normal -0.19 0.69 0.69
outer loop
vertex -33 8.1 24
vertex -33 8.9 23.2
vertex -36.9 7.8 23.2
endloop
endfacet
facet normal -0.19 0.69 0.69
outer loop
vertex -33 8.1 24
vertex -36.9 7.8 23.2
vertex -36.5 7.2 24
endloop
endfacet
facet normal 0 -0.71 0.71
outer loop
vertex -46 -81.1 24
vertex 46.6 -81.9 23.2
vertex 46.3 -81.1 24
endloop
endfacet
facet normal 0 -0.71 0.71
outer loop
vertex -46 -81.1 24
vertex -46.3 -81.9 23.2
vertex 46.6 -81.9 23.2
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex -15 8.9 23.2
vertex -33 8.9 23.2
vertex -33 8.1 24
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex -15 8.1 24
vertex -15 8.9 23.2
vertex -33 8.1 24
endloop
endfacet
facet normal 0.5 -0.5 0.71
outer loop
vertex 46.3 -81.1 24
vertex 53.2 -75.4 23.2
vertex 52.4 -75 24
endloop
endfacet
facet normal 0.5 -0.5 0.71
outer loop
vertex 46.3 -81.1 24
vertex 46.6 -81.9 23.2
vertex 53.2 -75.4 23.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -15 7.3 22
vertex -15 7.3 -1
vertex -15 8.9 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -15 7.3 22
vertex -15 8.9 -1
vertex -15 8.9 23.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -15 8.1 24
vertex -15 7.3 22
vertex -15 8.9 23.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -15 2.2 24
vertex -15 2.2 22
vertex -15 7.3 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -15 2.2 24
vertex -15 7.3 22
vertex -15 8.1 24
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 19 2.2 24
vertex 19 2.2 22
vertex -15 2.2 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 19 2.2 24
vertex -15 2.2 22
vertex -15 2.2 24
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex 19.6 -33.2 22
vertex 24.2 -47.4 22
vertex 24.2 -47.4 24
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex 19.6 -33.2 22
vertex 24.2 -47.4 24
vertex 19.6 -33.2 24
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 7.6 -24.5 22
vertex 19.6 -33.2 24
vertex 7.6 -24.5 24
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex 7.6 -24.5 22
vertex 19.6 -33.2 22
vertex 19.6 -33.2 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -7.2 -24.5 22
vertex 7.6 -24.5 24
vertex -7.2 -24.5 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -7.2 -24.5 22
vertex 7.6 -24.5 22
vertex 7.6 -24.5 24
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -19.2 -33.2 22
vertex -7.2 -24.5 24
vertex -19.2 -33.2 24
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -19.2 -33.2 22
vertex -7.2 -24.5 22
vertex -7.2 -24.5 24
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -23.8 -47.4 22
vertex -19.2 -33.2 24
vertex -23.8 -47.4 24
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -23.8 -47.4 22
vertex -19.2 -33.2 22
vertex -19.2 -33.2 24
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -19.2 -61.5 22
vertex -23.8 -47.4 24
vertex -19.2 -61.5 24
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -19.2 -61.5 22
vertex -23.8 -47.4 22
vertex -23.8 -47.4 24
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -7.2 -70.2 22
vertex -19.2 -61.5 24
vertex -7.2 -70.2 24
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -7.2 -70.2 22
vertex -19.2 -61.5 22
vertex -19.2 -61.5 24
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 7.6 -70.2 22
vertex -7.2 -70.2 24
vertex 7.6 -70.2 24
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 7.6 -70.2 22
vertex -7.2 -70.2 22
vertex -7.2 -70.2 24
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex 19.6 -61.5 22
vertex 7.6 -70.2 24
vertex 19.6 -61.5 24
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex 19.6 -61.5 22
vertex 7.6 -70.2 22
vertex 7.6 -70.2 24
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex 24.2 -47.4 22
vertex 19.6 -61.5 24
vertex 24.2 -47.4 24
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex 24.2 -47.4 22
vertex 19.6 -61.5 22
vertex 19.6 -61.5 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 37 -20 24
vertex 35 -20 22
vertex 37 -20 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 37 -20 24
vertex 35 -20 24
vertex 35 -20 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 35 -38 24
vertex 35 -38 22
vertex 35 -20 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 35 -38 24
vertex 35 -20 22
vertex 35 -20 24
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 37 -38 24
vertex 37 -20 22
vertex 37 -38 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 37 -38 24
vertex 37 -20 24
vertex 37 -20 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 37 -38 24
vertex 37 -38 22
vertex 35 -38 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 37 -38 24
vertex 35 -38 22
vertex 35 -38 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 32 -20 24
vertex 30 -20 22
vertex 32 -20 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 32 -20 24
vertex 30 -20 24
vertex 30 -20 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 30 -38 24
vertex 30 -38 22
vertex 30 -20 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 30 -38 24
vertex 30 -20 22
vertex 30 -20 24
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 32 -38 24
vertex 32 -20 22
vertex 32 -38 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 32 -38 24
vertex 32 -20 24
vertex 32 -20 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 32 -38 24
vertex 32 -38 22
vertex 30 -38 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 32 -38 24
vertex 30 -38 22
vertex 30 -38 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27 -20 24
vertex 25 -20 22
vertex 27 -20 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27 -20 24
vertex 25 -20 24
vertex 25 -20 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 25 -38 24
vertex 25 -38 22
vertex 25 -20 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 25 -38 24
vertex 25 -20 22
vertex 25 -20 24
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27 -38 24
vertex 27 -20 22
vertex 27 -38 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27 -38 24
vertex 27 -20 24
vertex 27 -20 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27 -38 24
vertex 27 -38 22
vertex 25 -38 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27 -38 24
vertex 25 -38 22
vertex 25 -38 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 7 -3 24
vertex 5 -3 22
vertex 7 -3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 7 -3 24
vertex 5 -3 24
vertex 5 -3 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 7 -14 24
vertex 7 -3 22
vertex 7 -14 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 7 -14 24
vertex 7 -3 24
vertex 7 -3 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 7 -14 24
vertex 7 -14 22
vertex 5 -14 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 7 -14 24
vertex 5 -14 22
vertex 5 -14 24
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 5 -14 24
vertex 5 -14 22
vertex 5 -3 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 5 -14 24
vertex 5 -3 22
vertex 5 -3 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 2 -3 24
vertex 0 -3 22
vertex 2 -3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 2 -3 24
vertex 0 -3 24
vertex 0 -3 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 0 -14 24
vertex 0 -14 22
vertex 0 -3 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 0 -14 24
vertex 0 -3 22
vertex 0 -3 24
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 2 -14 24
vertex 2 -3 22
vertex 2 -14 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 2 -14 24
vertex 2 -3 24
vertex 2 -3 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 2 -14 24
vertex 2 -14 22
vertex 0 -14 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 2 -14 24
vertex 0 -14 22
vertex 0 -14 24
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex -27.3 -22.8 22
vertex -26.4 -25.4 22
vertex -26.4 -25.4 24
endloop
endfacet
facet normal -0.95 -0.31 0
outer loop
vertex -27.3 -22.8 22
vertex -26.4 -25.4 24
vertex -27.3 -22.8 24
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex -29.5 -21.1 22
vertex -27.3 -22.8 24
vertex -29.5 -21.1 24
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex -29.5 -21.1 22
vertex -27.3 -22.8 22
vertex -27.3 -22.8 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -32.3 -21.1 22
vertex -29.5 -21.1 24
vertex -32.3 -21.1 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -32.3 -21.1 22
vertex -29.5 -21.1 22
vertex -29.5 -21.1 24
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -34.5 -22.8 22
vertex -32.3 -21.1 24
vertex -34.5 -22.8 24
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -34.5 -22.8 22
vertex -32.3 -21.1 22
vertex -32.3 -21.1 24
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -35.4 -25.4 22
vertex -34.5 -22.8 24
vertex -35.4 -25.4 24
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -35.4 -25.4 22
vertex -34.5 -22.8 22
vertex -34.5 -22.8 24
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -34.5 -28 22
vertex -35.4 -25.4 24
vertex -34.5 -28 24
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -34.5 -28 22
vertex -35.4 -25.4 22
vertex -35.4 -25.4 24
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -32.3 -29.7 22
vertex -34.5 -28 24
vertex -32.3 -29.7 24
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -32.3 -29.7 22
vertex -34.5 -28 22
vertex -34.5 -28 24
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -29.5 -29.7 22
vertex -32.3 -29.7 24
vertex -29.5 -29.7 24
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -29.5 -29.7 22
vertex -32.3 -29.7 22
vertex -32.3 -29.7 24
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex -27.3 -28 22
vertex -29.5 -29.7 24
vertex -27.3 -28 24
endloop
endfacet
facet normal -0.59 0.81 0
outer loop
vertex -27.3 -28 22
vertex -29.5 -29.7 22
vertex -29.5 -29.7 24
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex -26.4 -25.4 22
vertex -27.3 -28 24
vertex -26.4 -25.4 24
endloop
endfacet
facet normal -0.95 0.31 0
outer loop
vertex -26.4 -25.4 22
vertex -27.3 -28 22
vertex -27.3 -28 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -3 -3 24
vertex -5 -3 22
vertex -3 -3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -3 -3 24
vertex -5 -3 24
vertex -5 -3 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -5 -14 24
vertex -5 -14 22
vertex -5 -3 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -5 -14 24
vertex -5 -3 22
vertex -5 -3 24
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -3 -14 24
vertex -3 -3 22
vertex -3 -14 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -3 -14 24
vertex -3 -3 24
vertex -3 -3 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -3 -14 24
vertex -3 -14 22
vertex -5 -14 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -3 -14 24
vertex -5 -14 22
vertex -5 -14 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -8 -3 24
vertex -10 -3 22
vertex -8 -3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -8 -3 24
vertex -10 -3 24
vertex -10 -3 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -10 -14 24
vertex -10 -14 22
vertex -10 -3 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -10 -14 24
vertex -10 -3 22
vertex -10 -3 24
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -8 -14 24
vertex -8 -3 22
vertex -8 -14 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -8 -14 24
vertex -8 -3 24
vertex -8 -3 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -8 -14 24
vertex -8 -14 22
vertex -10 -14 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -8 -14 24
vertex -10 -14 22
vertex -10 -14 24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -23.5 -9.2 24
vertex -40.7 -9.2 22
vertex -23.5 -9.2 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -23.5 -9.2 24
vertex -41 -9.2 24
vertex -40.7 -9.2 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -41 -19 24
vertex -41 -19 22
vertex -41 -9.5 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -41 -19 24
vertex -41 -9.5 22
vertex -41 -9.2 24
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -23.5 -19 24
vertex -23.5 -9.2 22
vertex -23.5 -19 22
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -23.5 -19 24
vertex -23.5 -9.2 24
vertex -23.5 -9.2 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -23.5 -19 24
vertex -23.5 -19 22
vertex -41 -19 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -23.5 -19 24
vertex -41 -19 22
vertex -41 -19 24
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -41 -9.5 17
vertex -41 -9.5 22
vertex -51.2 -19.8 22
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -51.2 -19.8 -1
vertex -41 -9.5 17
vertex -51.2 -19.8 22
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -39.4 -7.9 5.5
vertex -41 -9.5 17
vertex -51.2 -19.8 -1
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -39.1 -7.7 5.5
vertex -39.1 -7.7 22
vertex -40.7 -9.2 17
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -39.4 -7.9 -1
vertex -39.4 -7.9 5.5
vertex -51.2 -19.8 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -39.1 1.2 5.5
vertex -39.1 -7.7 22
vertex -39.1 -7.7 5.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -39.1 1.2 5.5
vertex -39.1 1.2 22
vertex -39.1 -7.7 22
endloop
endfacet
facet normal 0.97 -0.26 0
outer loop
vertex -39.1 1.2 5.5
vertex -38.3 4.2 22
vertex -39.1 1.2 22
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -38.3 4.2 5.5
vertex -36.1 6.5 22
vertex -38.3 4.2 22
endloop
endfacet
facet normal 0.97 -0.26 0
outer loop
vertex -38.3 4.2 5.5
vertex -38.3 4.2 22
vertex -39.1 1.2 5.5
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -36.1 6.5 5.5
vertex -36.1 6.5 22
vertex -38.3 4.2 5.5
endloop
endfacet
facet normal 0.26 -0.97 0
outer loop
vertex -33 7.3 5.5
vertex -33 7.3 22
vertex -36.1 6.5 22
endloop
endfacet
facet normal 0.26 -0.97 0
outer loop
vertex -33 7.3 5.5
vertex -36.1 6.5 22
vertex -36.1 6.5 5.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -29.1 7.3 21.9
vertex -29.4 7.3 22
vertex -33 7.3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -28.8 7.3 21.7
vertex -29.1 7.3 21.9
vertex -33 7.3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -31 7.3 5.5
vertex -33 7.3 22
vertex -33 7.3 5.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -31 7.3 5.5
vertex -28.3 7.3 21.6
vertex -28.6 7.3 21.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -31 7.3 5.5
vertex -28.6 7.3 21.7
vertex -33 7.3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -31 7.3 -1
vertex -28.3 7.3 3
vertex -31 7.3 5.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26.7 7.3 3
vertex -26.4 7.3 21.7
vertex -26.7 7.3 21.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26.7 7.3 3
vertex -26.2 7.3 21.7
vertex -26.4 7.3 21.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26.7 7.3 3
vertex -25.9 7.3 21.9
vertex -26.2 7.3 21.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26.7 7.3 3
vertex -25.6 7.3 22
vertex -25.9 7.3 21.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26.7 7.3 3
vertex -15 7.3 22
vertex -25.6 7.3 22
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26.7 7.3 3
vertex -28.3 7.3 3
vertex -31 7.3 -1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -15 7.3 -1
vertex -15 7.3 22
vertex -26.7 7.3 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -15 7.3 -1
vertex -26.7 7.3 3
vertex -31 7.3 -1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -28.3 7.3 21.6
vertex -31 7.3 5.5
vertex -28.3 7.3 3
endloop
endfacet
facet normal -0.18 0.79 -0.59
outer loop
vertex -28.8 7.3 21.7
vertex -28.3 7 21.1
vertex -28.3 6.7 20.7
endloop
endfacet
facet normal -0.44 0.72 -0.54
outer loop
vertex -30.2 5 20
vertex -28.3 6.7 20.7
vertex -28.3 6.1 20
endloop
endfacet
facet normal -0.25 0.76 -0.6
outer loop
vertex -29.1 7.3 21.9
vertex -28.8 7.3 21.7
vertex -28.3 6.7 20.7
endloop
endfacet
facet normal -0.36 0.68 -0.64
outer loop
vertex -29.1 7.3 21.9
vertex -28.3 6.7 20.7
vertex -30.2 5 20
endloop
endfacet
facet normal -0.32 0.68 -0.66
outer loop
vertex -29.4 7.3 22
vertex -29.1 7.3 21.9
vertex -30.2 5 20
endloop
endfacet
facet normal -0.74 0.29 -0.61
outer loop
vertex -31.7 5.4 22
vertex -30.2 5 20
vertex -31 2.9 20
endloop
endfacet
facet normal -0.54 0.65 -0.54
outer loop
vertex -31.7 5.4 22
vertex -29.4 7.3 22
vertex -30.2 5 20
endloop
endfacet
facet normal 0.62 0.49 -0.6
outer loop
vertex -23.3 5.4 22
vertex -24.3 4.2 20
vertex -25.3 5.4 20
endloop
endfacet
facet normal 0.81 0.22 -0.54
outer loop
vertex -23.3 5.4 22
vertex -22.6 2.5 22
vertex -24.3 4.2 20
endloop
endfacet
facet normal 0.36 0.75 -0.56
outer loop
vertex -26.7 6.7 20.7
vertex -25.3 5.4 20
vertex -26.7 6.1 20
endloop
endfacet
facet normal 0.55 0.65 -0.52
outer loop
vertex -25.6 7.3 22
vertex -23.3 5.4 22
vertex -25.3 5.4 20
endloop
endfacet
facet normal 0.31 0.72 -0.62
outer loop
vertex -25.9 7.3 21.9
vertex -25.3 5.4 20
vertex -26.7 6.7 20.7
endloop
endfacet
facet normal 0.31 0.72 -0.62
outer loop
vertex -25.9 7.3 21.9
vertex -25.6 7.3 22
vertex -25.3 5.4 20
endloop
endfacet
facet normal 0.18 0.79 -0.59
outer loop
vertex -26.2 7.3 21.7
vertex -26.7 6.7 20.7
vertex -26.7 7 21.1
endloop
endfacet
facet normal 0.25 0.76 -0.6
outer loop
vertex -26.2 7.3 21.7
vertex -25.9 7.3 21.9
vertex -26.7 6.7 20.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -64.2 13.5
vertex -51.2 -72 21.8
vertex -51.2 -72.2 21.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -64.2 13.5
vertex -51.2 -71.9 21.9
vertex -51.2 -72 21.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -64.2 13.5
vertex -51.2 -71.7 21.9
vertex -51.2 -71.9 21.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -64.2 13.5
vertex -51.2 -71.6 22
vertex -51.2 -71.7 21.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -73.8 3
vertex -51.2 -73.8 21.8
vertex -51.2 -74 21.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -73.8 3
vertex -51.2 -74 21.8
vertex -51.2 -74.7 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -74.7 -1
vertex -51.2 -72.2 3
vertex -51.2 -73.8 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -74.7 -1
vertex -51.2 -73.8 3
vertex -51.2 -74.7 22
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -64.2 -1
vertex -51.2 -72.2 3
vertex -51.2 -74.7 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -64.2 -1
vertex -51.2 -64.2 13.5
vertex -51.2 -72.2 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -46.6 13.5
vertex -51.2 -71.6 22
vertex -51.2 -64.2 13.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -19.8 22
vertex -51.2 -71.6 22
vertex -51.2 -46.6 13.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -30 8
vertex -51.2 -46.6 13.5
vertex -51.2 -46.6 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -30 8
vertex -51.2 -19.8 22
vertex -51.2 -46.6 13.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -30 -1
vertex -51.2 -30 8
vertex -51.2 -46.6 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -20 8
vertex -51.2 -19.8 22
vertex -51.2 -30 8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -19.8 -1
vertex -51.2 -20 8
vertex -51.2 -20 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -72.2 3
vertex -51.2 -64.2 13.5
vertex -51.2 -72.2 21.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -51.2 -19.8 22
vertex -51.2 -20 8
vertex -51.2 -19.8 -1
endloop
endfacet
facet normal -0.67 -0.39 -0.63
outer loop
vertex -50.3 -75.6 21.6
vertex -49.9 -73.8 20
vertex -48.9 -75.5 20
endloop
endfacet
facet normal -0.76 -0.31 -0.57
outer loop
vertex -50.3 -75.6 21.6
vertex -50.9 -73.8 21.3
vertex -50.5 -73.8 20.8
endloop
endfacet
facet normal -0.76 -0.31 -0.57
outer loop
vertex -50.3 -75.6 21.6
vertex -50.5 -73.8 20.8
vertex -49.9 -73.8 20
endloop
endfacet
facet normal -0.68 -0.3 -0.67
outer loop
vertex -50.3 -75.6 21.6
vertex -51.1 -74.8 22
vertex -50.9 -73.8 21.3
endloop
endfacet
facet normal -0.61 -0.53 -0.58
outer loop
vertex -49.6 -76.4 21.5
vertex -50.3 -75.6 21.6
vertex -48.9 -75.5 20
endloop
endfacet
facet normal -0.73 0.42 -0.54
outer loop
vertex -50.5 -72.2 20.8
vertex -48.9 -70.5 20
vertex -49.9 -72.2 20
endloop
endfacet
facet normal -0.7 0.36 -0.62
outer loop
vertex -51.2 -71.6 22
vertex -48.9 -70.5 20
vertex -50.5 -72.2 20.8
endloop
endfacet
facet normal -0.79 0.18 -0.58
outer loop
vertex -51.2 -71.6 22
vertex -50.5 -72.2 20.8
vertex -50.9 -72.2 21.3
endloop
endfacet
facet normal -0.69 0.46 -0.55
outer loop
vertex -51.2 -71.6 22
vertex -49.6 -69.2 22
vertex -48.9 -70.5 20
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -49.6 -76.4 21.5
vertex -48.3 -77.6 22
vertex -45.7 -80.3 22
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -45.7 -80.3 -1
vertex -49.6 -76.4 21.5
vertex -45.7 -80.3 22
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -51.2 -74.7 -1
vertex -50.3 -75.6 21.6
vertex -49.6 -76.4 21.5
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -51.2 -74.7 -1
vertex -49.6 -76.4 21.5
vertex -45.7 -80.3 -1
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -51.2 -74.7 -1
vertex -51.2 -74.7 22
vertex -50.3 -75.6 21.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 46 -80.3 -1
vertex 41.5 -80.3 17
vertex 46 -80.3 22
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 41.5 -80.3 -1
vertex 41.5 -80.3 17
vertex 46 -80.3 -1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -40.5 -80.3 17
vertex 46 -80.3 22
vertex 41.5 -80.3 17
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -45.7 -80.3 22
vertex 46 -80.3 22
vertex -40.5 -80.3 17
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -45.7 -80.3 -1
vertex -40.5 -80.3 17
vertex -40.5 -80.3 -1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -45.7 -80.3 -1
vertex -45.7 -80.3 22
vertex -40.5 -80.3 17
endloop
endfacet
facet normal 0.98 0.22 0.01
outer loop
vertex 31.2 3.7 5.5
vertex 31 4.2 20
vertex 31.3 2.7 20
endloop
endfacet
facet normal 0.78 0.62 0
outer loop
vertex 31 4.1 5.5
vertex 30 5.4 20
vertex 31 4.2 20
endloop
endfacet
facet normal 0.94 0.34 0
outer loop
vertex 31 4.1 5.5
vertex 31 4.2 20
vertex 31.2 3.7 5.5
endloop
endfacet
facet normal 0.75 0.66 0
outer loop
vertex 29.6 5.7 0
vertex 31 4.1 5.5
vertex 31 4.1 0
endloop
endfacet
facet normal 0.44 0.9 0
outer loop
vertex 28.6 6.1 3
vertex 28.6 6.1 20
vertex 30 5.4 20
endloop
endfacet
facet normal 0.65 0.76 -0.02
outer loop
vertex 28.6 6.1 3
vertex 30 5.4 20
vertex 31 4.1 5.5
endloop
endfacet
facet normal 0.58 0.81 0.09
outer loop
vertex 28.6 6.1 3
vertex 31 4.1 5.5
vertex 29.6 5.7 0
endloop
endfacet
facet normal -0.52 0.85 0
outer loop
vertex 27 6.1 3
vertex 25.1 5 20
vertex 27 6.1 20
endloop
endfacet
facet normal -0.15 0.99 0
outer loop
vertex 27.6 6.2 0
vertex 27 6.1 3
vertex 27.5 6.2 3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27.6 6.2 0
vertex 27.5 6.2 3
vertex 28.1 6.2 3
endloop
endfacet
facet normal 0.15 0.99 -0.02
outer loop
vertex 27.6 6.2 0
vertex 28.1 6.2 3
vertex 28.6 6.1 3
endloop
endfacet
facet normal 0.24 0.97 -0.05
outer loop
vertex 27.6 6.2 0
vertex 28.6 6.1 3
vertex 29.6 5.7 0
endloop
endfacet
facet normal -0.45 0.89 0.01
outer loop
vertex 25.6 5.5 0
vertex 25.1 5 20
vertex 27 6.1 3
endloop
endfacet
facet normal -0.35 0.94 -0.04
outer loop
vertex 25.6 5.5 0
vertex 27 6.1 3
vertex 27.6 6.2 0
endloop
endfacet
facet normal -0.93 0.37 0.01
outer loop
vertex 24.5 3.7 0
vertex 24.3 2.9 20
vertex 25.1 5 20
endloop
endfacet
facet normal -0.82 0.57 -0.01
outer loop
vertex 24.5 3.7 0
vertex 25.1 5 20
vertex 25.6 5.5 0
endloop
endfacet
facet normal -0.97 -0.26 0.01
outer loop
vertex 24.5 1.7 0
vertex 24.9 0.8 20
vertex 24.3 2.9 20
endloop
endfacet
facet normal -1 0 -0.01
outer loop
vertex 24.5 1.7 0
vertex 24.3 2.9 20
vertex 24.5 3.7 0
endloop
endfacet
facet normal -0.62 -0.78 0.01
outer loop
vertex 25.6 -0.1 0
vertex 26.6 -0.6 20
vertex 24.9 0.8 20
endloop
endfacet
facet normal -0.82 -0.57 -0.01
outer loop
vertex 25.6 -0.1 0
vertex 24.9 0.8 20
vertex 24.5 1.7 0
endloop
endfacet
facet normal 0.54 -0.78 0.32
outer loop
vertex 30.6 0.6 20
vertex 28.8 -0.7 20
vertex 30 0 19.5
endloop
endfacet
facet normal -0.03 -1 0.01
outer loop
vertex 27.6 -0.8 0
vertex 28.8 -0.7 20
vertex 26.6 -0.6 20
endloop
endfacet
facet normal -0.35 -0.94 -0.01
outer loop
vertex 27.6 -0.8 0
vertex 26.6 -0.6 20
vertex 25.6 -0.1 0
endloop
endfacet
facet normal 0.35 -0.94 -0.01
outer loop
vertex 30 0 8.5
vertex 28.8 -0.7 20
vertex 27.6 -0.8 0
endloop
endfacet
facet normal 0.24 -0.97 0.02
outer loop
vertex 29.6 -0.3 0
vertex 30 0 8.5
vertex 27.6 -0.8 0
endloop
endfacet
facet normal 0.79 -0.62 -0.01
outer loop
vertex 31 1.3 5.5
vertex 30.6 0.6 20
vertex 30 0 8.5
endloop
endfacet
facet normal 0.95 -0.31 0.01
outer loop
vertex 31.2 1.7 5.5
vertex 31.3 2.7 20
vertex 30.6 0.6 20
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 41.5 -81.9 17
vertex 41.5 -80.3 -1
vertex 41.5 -81.9 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 41.5 -81.9 17
vertex 41.5 -80.3 17
vertex 41.5 -80.3 -1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 46.6 -81.9 -1
vertex 46.6 -81.9 23.2
vertex 41.5 -81.9 17
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 41.5 -81.9 -1
vertex 46.6 -81.9 -1
vertex 41.5 -81.9 17
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -40.5 -81.9 17
vertex 46.6 -81.9 23.2
vertex -46.3 -81.9 23.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -40.5 -81.9 17
vertex 41.5 -81.9 17
vertex 46.6 -81.9 23.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46.3 -81.9 -1
vertex -40.5 -81.9 -1
vertex -40.5 -81.9 17
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46.3 -81.9 -1
vertex -40.5 -81.9 17
vertex -46.3 -81.9 23.2
endloop
endfacet
facet normal 0.99 0.12 -0.01
outer loop
vertex 50.3 -73 0
vertex 50.3 -72.5 3
vertex 50.3 -72.7 3
endloop
endfacet
facet normal 1 0.04 0
outer loop
vertex 50.3 -73 0
vertex 50.3 -72.7 3
vertex 50.3 -73 3
endloop
endfacet
facet normal 0.85 0.53 0
outer loop
vertex 50.2 -72.2 3
vertex 49 -70.3 20
vertex 50.2 -72.2 20
endloop
endfacet
facet normal 0.98 0.19 -0.02
outer loop
vertex 50.2 -72.2 3
vertex 50.3 -72.5 3
vertex 50.3 -73 0
endloop
endfacet
facet normal 0.9 0.44 0.01
outer loop
vertex 49.6 -70.9 0
vertex 49 -70.3 20
vertex 50.2 -72.2 3
endloop
endfacet
facet normal 0.95 0.31 -0.05
outer loop
vertex 49.6 -70.9 0
vertex 50.2 -72.2 3
vertex 50.3 -73 0
endloop
endfacet
facet normal 0.36 0.93 0.01
outer loop
vertex 47.9 -69.7 0
vertex 47 -69.5 20
vertex 49 -70.3 20
endloop
endfacet
facet normal 0.59 0.81 -0.01
outer loop
vertex 47.9 -69.7 0
vertex 49 -70.3 20
vertex 49.6 -70.9 0
endloop
endfacet
facet normal -0.27 0.96 0.01
outer loop
vertex 45.7 -69.7 0
vertex 44.8 -70.1 20
vertex 47 -69.5 20
endloop
endfacet
facet normal 0 1 -0.01
outer loop
vertex 45.7 -69.7 0
vertex 47 -69.5 20
vertex 47.9 -69.7 0
endloop
endfacet
facet normal -0.8 0.6 0.01
outer loop
vertex 44 -70.9 0
vertex 43.5 -71.9 20
vertex 44.8 -70.1 20
endloop
endfacet
facet normal -0.59 0.81 -0.01
outer loop
vertex 44 -70.9 0
vertex 44.8 -70.1 20
vertex 45.7 -69.7 0
endloop
endfacet
facet normal -1 0 0.01
outer loop
vertex 43.3 -73 0
vertex 43.5 -74.1 20
vertex 43.5 -71.9 20
endloop
endfacet
facet normal -0.95 0.31 -0.01
outer loop
vertex 43.3 -73 0
vertex 43.5 -71.9 20
vertex 44 -70.9 0
endloop
endfacet
facet normal -0.8 -0.6 0.01
outer loop
vertex 44 -75.1 0
vertex 44.8 -75.9 20
vertex 43.5 -74.1 20
endloop
endfacet
facet normal -0.95 -0.31 -0.01
outer loop
vertex 44 -75.1 0
vertex 43.5 -74.1 20
vertex 43.3 -73 0
endloop
endfacet
facet normal -0.27 -0.96 0.01
outer loop
vertex 45.7 -76.3 0
vertex 47 -76.5 20
vertex 44.8 -75.9 20
endloop
endfacet
facet normal -0.59 -0.81 -0.01
outer loop
vertex 45.7 -76.3 0
vertex 44.8 -75.9 20
vertex 44 -75.1 0
endloop
endfacet
facet normal 0.36 -0.93 0.01
outer loop
vertex 47.9 -76.3 0
vertex 49 -75.7 20
vertex 47 -76.5 20
endloop
endfacet
facet normal 0 -1 -0.01
outer loop
vertex 47.9 -76.3 0
vertex 47 -76.5 20
vertex 45.7 -76.3 0
endloop
endfacet
facet normal 0.59 -0.81 -0.01
outer loop
vertex 49.6 -75.1 0
vertex 49 -75.7 20
vertex 47.9 -76.3 0
endloop
endfacet
facet normal 0.85 -0.53 0
outer loop
vertex 50.2 -73.8 3
vertex 50.2 -73.8 20
vertex 49 -75.7 20
endloop
endfacet
facet normal 0.9 -0.44 0.01
outer loop
vertex 50.2 -73.8 3
vertex 49 -75.7 20
vertex 49.6 -75.1 0
endloop
endfacet
facet normal 1 -0.04 0
outer loop
vertex 50.3 -73 0
vertex 50.3 -73 3
vertex 50.3 -73.3 3
endloop
endfacet
facet normal 0.99 -0.12 -0.01
outer loop
vertex 50.3 -73 0
vertex 50.3 -73.3 3
vertex 50.3 -73.5 3
endloop
endfacet
facet normal 0.98 -0.19 -0.02
outer loop
vertex 50.3 -73 0
vertex 50.3 -73.5 3
vertex 50.2 -73.8 3
endloop
endfacet
facet normal 0.95 -0.31 -0.05
outer loop
vertex 50.3 -73 0
vertex 50.2 -73.8 3
vertex 49.6 -75.1 0
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -52.9 -19.1 -1
vertex -52.9 -19.1 23.2
vertex -40.8 -7 23.2
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -40.7 -7 -1
vertex -52.9 -19.1 -1
vertex -40.8 -7 23.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -52.9 -75.4 -1
vertex -52.9 -75.4 23.2
vertex -52.9 -64.2 13.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -52.9 -64.2 -1
vertex -52.9 -75.4 -1
vertex -52.9 -64.2 13.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -52.9 -46.6 13.5
vertex -52.9 -64.2 13.5
vertex -52.9 -75.4 23.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -52.9 -19.1 23.2
vertex -52.9 -46.6 13.5
vertex -52.9 -75.4 23.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -52.9 -30 8
vertex -52.9 -46.6 -1
vertex -52.9 -46.6 13.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -52.9 -30 8
vertex -52.9 -46.6 13.5
vertex -52.9 -19.1 23.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -52.9 -30 -1
vertex -52.9 -46.6 -1
vertex -52.9 -30 8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -52.9 -20 8
vertex -52.9 -30 8
vertex -52.9 -19.1 23.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -52.9 -19.1 -1
vertex -52.9 -20 -1
vertex -52.9 -20 8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -52.9 -19.1 23.2
vertex -52.9 -19.1 -1
vertex -52.9 -20 8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -40.8 1.2 -1
vertex -40.7 -7 -1
vertex -40.8 -7 23.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -40.8 1.2 -1
vertex -40.8 -7 23.2
vertex -40.8 1.2 23.2
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex -46.3 -81.9 -1
vertex -46.3 -81.9 23.2
vertex -52.9 -75.4 23.2
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex -52.9 -75.4 -1
vertex -46.3 -81.9 -1
vertex -52.9 -75.4 23.2
endloop
endfacet
facet normal -0.95 0.3 0
outer loop
vertex -39.4 5.6 5.5
vertex -40.8 1.2 -1
vertex -40.8 1.2 23.2
endloop
endfacet
facet normal -0.97 0.26 -0.01
outer loop
vertex -39.4 5.6 5.5
vertex -40.8 1.2 23.2
vertex -39.7 5 23.2
endloop
endfacet
facet normal -0.95 0.3 0.05
outer loop
vertex -40.1 4.2 -1
vertex -40.6 2.7 -1
vertex -39.4 5.6 5.5
endloop
endfacet
facet normal -0.71 0.71 0.01
outer loop
vertex -37.6 7.4 5.5
vertex -39.7 5 23.2
vertex -36.9 7.8 23.2
endloop
endfacet
facet normal -0.72 0.7 0.01
outer loop
vertex -37.6 7.4 5.5
vertex -39.4 5.6 5.5
vertex -39.7 5 23.2
endloop
endfacet
facet normal -0.87 0.49 0
outer loop
vertex -39.4 5.6 -1
vertex -40.1 4.2 -1
vertex -39.4 5.6 5.5
endloop
endfacet
facet normal -0.26 0.97 0.01
outer loop
vertex -35.5 8.5 5.5
vertex -36.9 7.8 23.2
vertex -33 8.9 23.2
endloop
endfacet
facet normal -0.46 0.89 -0.01
outer loop
vertex -35.5 8.5 5.5
vertex -37.6 7.4 5.5
vertex -36.9 7.8 23.2
endloop
endfacet
facet normal -0.16 0.99 0
outer loop
vertex -33 8.9 5.5
vertex -35.5 8.5 5.5
vertex -33 8.9 23.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -31 8.9 5.5
vertex -33 8.9 5.5
vertex -33 8.9 23.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -31 8.9 5.5
vertex -33 8.9 23.2
vertex -15 8.9 23.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -15 8.9 -1
vertex -31 8.9 -1
vertex -31 8.9 5.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -15 8.9 -1
vertex -31 8.9 5.5
vertex -15 8.9 23.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -31 8.9 -1
vertex -15 8.9 -1
vertex -15 7.3 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -31 8.9 -1
vertex -15 7.3 -1
vertex -31 7.3 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -52.9 -20 -1
vertex -51.2 -19.8 -1
vertex -51.2 -20 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -52.9 -19.1 -1
vertex -51.2 -19.8 -1
vertex -52.9 -20 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -40.7 -7 -1
vertex -39.4 -7.9 -1
vertex -51.2 -19.8 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -40.7 -7 -1
vertex -51.2 -19.8 -1
vertex -52.9 -19.1 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -40.8 1.2 -1
vertex -39.4 -7.9 -1
vertex -40.7 -7 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -39.4 5.6 -1
vertex -40.8 1.2 -1
vertex -40.6 2.7 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -39.4 5.6 -1
vertex -40.6 2.7 -1
vertex -40.1 4.2 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -39.4 5.6 -1
vertex -39.4 -7.9 -1
vertex -40.8 1.2 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -39.4 -7.9 5.5
vertex -39.4 -7.9 -1
vertex -39.4 5.6 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -39.4 -7.9 5.5
vertex -39.4 5.6 -1
vertex -39.4 5.6 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -39.1 1.2 5.5
vertex -39.1 -7.7 5.5
vertex -39.4 -7.9 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -39.4 5.6 5.5
vertex -38.3 4.2 5.5
vertex -39.1 1.2 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -37.6 7.4 5.5
vertex -38.3 4.2 5.5
vertex -39.4 5.6 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -36.1 6.5 5.5
vertex -38.3 4.2 5.5
vertex -37.6 7.4 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35.5 8.5 5.5
vertex -36.1 6.5 5.5
vertex -37.6 7.4 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 7.3 5.5
vertex -36.1 6.5 5.5
vertex -35.5 8.5 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -33 8.9 5.5
vertex -33 7.3 5.5
vertex -35.5 8.5 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -31 8.9 5.5
vertex -31 7.3 5.5
vertex -33 7.3 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -31 8.9 5.5
vertex -33 7.3 5.5
vertex -33 8.9 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -39.4 5.6 5.5
vertex -39.1 1.2 5.5
vertex -39.4 -7.9 5.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -26.7 6.1 20
vertex -26.7 6.1 3
vertex -26.7 7.3 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -26.7 6.7 20.7
vertex -26.7 6.1 20
vertex -26.7 7.3 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -26.7 7 21.1
vertex -26.7 6.7 20.7
vertex -26.7 7.3 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -26.7 7.3 21.6
vertex -26.7 7 21.1
vertex -26.7 7.3 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28.3 7.3 3
vertex -27.8 6.2 3
vertex -28.3 6.1 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28.3 7.3 3
vertex -27.2 6.2 3
vertex -27.8 6.2 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.7 7.3 3
vertex -26.7 6.1 3
vertex -27.2 6.2 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.7 7.3 3
vertex -27.2 6.2 3
vertex -28.3 7.3 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -28.3 6.1 20
vertex -28.3 7.3 3
vertex -28.3 6.1 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -28.3 6.7 20.7
vertex -28.3 7.3 3
vertex -28.3 6.1 20
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -28.3 7 21.1
vertex -28.3 7.3 3
vertex -28.3 6.7 20.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -28.3 7.3 21.6
vertex -28.3 7.3 3
vertex -28.3 7 21.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -31 7.3 5.5
vertex -31 8.9 -1
vertex -31 7.3 -1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -31 7.3 5.5
vertex -31 8.9 5.5
vertex -31 8.9 -1
endloop
endfacet
facet normal 0.98 0.22 0
outer loop
vertex -24 2.7 0
vertex -24.3 4.2 20
vertex -24 2.7 20
endloop
endfacet
facet normal 0.78 0.62 0
outer loop
vertex -24.7 4.8 0
vertex -25.3 5.4 20
vertex -24.3 4.2 20
endloop
endfacet
facet normal 0.95 0.31 -0.01
outer loop
vertex -24.7 4.8 0
vertex -24.3 4.2 20
vertex -24 2.7 0
endloop
endfacet
facet normal 0.44 0.9 0
outer loop
vertex -26.7 6.1 3
vertex -26.7 6.1 20
vertex -25.3 5.4 20
endloop
endfacet
facet normal 0.54 0.84 -0.01
outer loop
vertex -26.7 6.1 3
vertex -25.3 5.4 20
vertex -24.7 4.8 0
endloop
endfacet
facet normal 0.59 0.81 0.03
outer loop
vertex -26.4 6 0
vertex -26.7 6.1 3
vertex -24.7 4.8 0
endloop
endfacet
facet normal 0.15 0.99 -0.01
outer loop
vertex -27.2 6.2 3
vertex -26.7 6.1 3
vertex -26.4 6 0
endloop
endfacet
facet normal -0.52 0.85 0
outer loop
vertex -28.3 6.1 3
vertex -30.2 5 20
vertex -28.3 6.1 20
endloop
endfacet
facet normal -0.15 0.99 -0.01
outer loop
vertex -28.6 6 0
vertex -28.3 6.1 3
vertex -27.8 6.2 3
endloop
endfacet
facet normal 0 1 -0.05
outer loop
vertex -28.6 6 0
vertex -27.8 6.2 3
vertex -27.2 6.2 3
endloop
endfacet
facet normal 0 1 -0.05
outer loop
vertex -28.6 6 0
vertex -27.2 6.2 3
vertex -26.4 6 0
endloop
endfacet
facet normal -0.59 0.81 0.03
outer loop
vertex -30.3 4.8 0
vertex -28.3 6.1 3
vertex -28.6 6 0
endloop
endfacet
facet normal -0.55 0.84 0
outer loop
vertex -30.3 4.8 0
vertex -30.2 5 20
vertex -28.3 6.1 3
endloop
endfacet
facet normal -0.93 0.37 0
outer loop
vertex -31 2.7 5.5
vertex -31 2.9 20
vertex -30.2 5 20
endloop
endfacet
facet normal -0.97 -0.26 0
outer loop
vertex -31 2.7 5.5
vertex -30.4 0.8 20
vertex -31 2.9 20
endloop
endfacet
facet normal -0.95 0.32 0
outer loop
vertex -31 2.7 5.5
vertex -30.2 5 20
vertex -30.3 4.8 0
endloop
endfacet
facet normal -0.62 -0.78 0
outer loop
vertex -30.3 0.6 0
vertex -28.7 -0.6 20
vertex -30.4 0.8 20
endloop
endfacet
facet normal -0.95 -0.3 0
outer loop
vertex -30.3 0.6 0
vertex -30.4 0.8 20
vertex -31 2.7 5.5
endloop
endfacet
facet normal -0.03 -1 0
outer loop
vertex -28.6 -0.6 0
vertex -26.5 -0.7 20
vertex -28.7 -0.6 20
endloop
endfacet
facet normal -0.59 -0.81 0
outer loop
vertex -28.6 -0.6 0
vertex -28.7 -0.6 20
vertex -30.3 0.6 0
endloop
endfacet
facet normal 0.57 -0.82 0
outer loop
vertex -26.4 -0.6 0
vertex -24.7 0.6 20
vertex -26.5 -0.7 20
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26.4 -0.6 0
vertex -26.5 -0.7 20
vertex -28.6 -0.6 0
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -24.7 0.6 0
vertex -24 2.7 20
vertex -24.7 0.6 20
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -24.7 0.6 0
vertex -24.7 0.6 20
vertex -26.4 -0.6 0
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -24 2.7 0
vertex -24 2.7 20
vertex -24.7 0.6 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.7 -80.3 -1
vertex -40.5 -80.3 -1
vertex -40.5 -81.9 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.7 -80.3 -1
vertex -40.5 -81.9 -1
vertex -46.3 -81.9 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -52.9 -75.4 -1
vertex -51.2 -74.7 -1
vertex -45.7 -80.3 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -52.9 -75.4 -1
vertex -45.7 -80.3 -1
vertex -46.3 -81.9 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -52.9 -64.2 -1
vertex -51.2 -64.2 -1
vertex -51.2 -74.7 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -52.9 -64.2 -1
vertex -51.2 -74.7 -1
vertex -52.9 -75.4 -1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -51.2 -64.2 13.5
vertex -51.2 -64.2 -1
vertex -52.9 -64.2 -1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -51.2 -64.2 13.5
vertex -52.9 -64.2 -1
vertex -52.9 -64.2 13.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.2 -46.6 13.5
vertex -52.9 -64.2 13.5
vertex -52.9 -46.6 13.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.2 -46.6 13.5
vertex -51.2 -64.2 13.5
vertex -52.9 -64.2 13.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -51.2 -46.6 13.5
vertex -52.9 -46.6 -1
vertex -51.2 -46.6 -1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -51.2 -46.6 13.5
vertex -52.9 -46.6 13.5
vertex -52.9 -46.6 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -52.9 -30 -1
vertex -51.2 -30 -1
vertex -51.2 -46.6 -1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -52.9 -30 -1
vertex -51.2 -46.6 -1
vertex -52.9 -46.6 -1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -51.2 -30 8
vertex -51.2 -30 -1
vertex -52.9 -30 -1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -51.2 -30 8
vertex -52.9 -30 -1
vertex -52.9 -30 8
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.2 -20 8
vertex -52.9 -30 8
vertex -52.9 -20 8
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51.2 -20 8
vertex -51.2 -30 8
vertex -52.9 -30 8
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -51.2 -20 8
vertex -52.9 -20 -1
vertex -51.2 -20 -1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -51.2 -20 8
vertex -52.9 -20 8
vertex -52.9 -20 -1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -49.9 -72.2 20
vertex -49.9 -72.2 3
vertex -51.2 -72.2 3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -50.5 -72.2 20.8
vertex -49.9 -72.2 20
vertex -51.2 -72.2 3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -50.9 -72.2 21.3
vertex -50.5 -72.2 20.8
vertex -51.2 -72.2 3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -51.2 -72.2 21.8
vertex -50.9 -72.2 21.3
vertex -51.2 -72.2 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50 -73.3 3
vertex -49.9 -73.8 3
vertex -51.2 -73.8 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50 -72.7 3
vertex -51.2 -73.8 3
vertex -51.2 -72.2 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50 -72.7 3
vertex -50 -73.3 3
vertex -51.2 -73.8 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -49.9 -72.2 3
vertex -50 -72.7 3
vertex -51.2 -72.2 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -49.9 -73.8 20
vertex -51.2 -73.8 3
vertex -49.9 -73.8 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -50.5 -73.8 20.8
vertex -51.2 -73.8 3
vertex -49.9 -73.8 20
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -50.9 -73.8 21.3
vertex -51.2 -73.8 3
vertex -50.5 -73.8 20.8
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -51.2 -73.8 21.8
vertex -51.2 -73.8 3
vertex -50.9 -73.8 21.3
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex -43 -73 0
vertex -43.6 -71.1 20
vertex -43 -73 20
endloop
endfacet
facet normal 0.64 0.77 0
outer loop
vertex -43.7 -70.9 0
vertex -45.1 -69.8 20
vertex -43.6 -71.1 20
endloop
endfacet
facet normal 0.95 0.31 0
outer loop
vertex -43.7 -70.9 0
vertex -43.6 -71.1 20
vertex -43 -73 0
endloop
endfacet
facet normal 0.12 0.99 0
outer loop
vertex -45.4 -69.7 0
vertex -47.1 -69.6 20
vertex -45.1 -69.8 20
endloop
endfacet
facet normal 0.59 0.81 0
outer loop
vertex -45.4 -69.7 0
vertex -45.1 -69.8 20
vertex -43.7 -70.9 0
endloop
endfacet
facet normal -0.45 0.89 0.01
outer loop
vertex -47.6 -69.7 0
vertex -48.9 -70.5 20
vertex -47.1 -69.6 20
endloop
endfacet
facet normal 0 1 -0.01
outer loop
vertex -47.6 -69.7 0
vertex -47.1 -69.6 20
vertex -45.4 -69.7 0
endloop
endfacet
facet normal -0.59 0.81 -0.01
outer loop
vertex -49.3 -70.9 0
vertex -48.9 -70.5 20
vertex -47.6 -69.7 0
endloop
endfacet
facet normal -0.87 0.5 0
outer loop
vertex -49.9 -72.2 3
vertex -49.9 -72.2 20
vertex -48.9 -70.5 20
endloop
endfacet
facet normal -0.9 0.43 0.01
outer loop
vertex -49.9 -72.2 3
vertex -48.9 -70.5 20
vertex -49.3 -70.9 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -50 -73 0
vertex -50 -73.3 3
vertex -50 -72.7 3
endloop
endfacet
facet normal -0.99 0.15 -0.01
outer loop
vertex -50 -73 0
vertex -50 -72.7 3
vertex -49.9 -72.2 3
endloop
endfacet
facet normal -0.95 0.31 -0.05
outer loop
vertex -50 -73 0
vertex -49.9 -72.2 3
vertex -49.3 -70.9 0
endloop
endfacet
facet normal -0.87 -0.5 0
outer loop
vertex -49.9 -73.8 3
vertex -48.9 -75.5 20
vertex -49.9 -73.8 20
endloop
endfacet
facet normal -0.99 -0.15 -0.01
outer loop
vertex -49.9 -73.8 3
vertex -50 -73.3 3
vertex -50 -73 0
endloop
endfacet
facet normal -0.9 -0.43 0.01
outer loop
vertex -49.3 -75.1 0
vertex -48.9 -75.5 20
vertex -49.9 -73.8 3
endloop
endfacet
facet normal -0.95 -0.31 -0.05
outer loop
vertex -49.3 -75.1 0
vertex -49.9 -73.8 3
vertex -50 -73 0
endloop
endfacet
facet normal -0.45 -0.89 0.01
outer loop
vertex -47.6 -76.3 0
vertex -47.1 -76.4 20
vertex -48.9 -75.5 20
endloop
endfacet
facet normal -0.59 -0.81 -0.01
outer loop
vertex -47.6 -76.3 0
vertex -48.9 -75.5 20
vertex -49.3 -75.1 0
endloop
endfacet
facet normal 0.12 -0.99 0
outer loop
vertex -45.4 -76.3 0
vertex -45.1 -76.2 20
vertex -47.1 -76.4 20
endloop
endfacet
facet normal 0 -1 -0.01
outer loop
vertex -45.4 -76.3 0
vertex -47.1 -76.4 20
vertex -47.6 -76.3 0
endloop
endfacet
facet normal 0.64 -0.77 0
outer loop
vertex -43.7 -75.1 0
vertex -43.6 -74.9 20
vertex -45.1 -76.2 20
endloop
endfacet
facet normal 0.59 -0.81 0
outer loop
vertex -43.7 -75.1 0
vertex -45.1 -76.2 20
vertex -45.4 -76.3 0
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex -43 -73 0
vertex -43 -73 20
vertex -43.6 -74.9 20
endloop
endfacet
facet normal 0.95 -0.31 0
outer loop
vertex -43 -73 0
vertex -43.6 -74.9 20
vertex -43.7 -75.1 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.5 -80.3 17
vertex -40.5 -81.9 17
vertex -40.5 -80.3 17
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.5 -80.3 17
vertex 41.5 -81.9 17
vertex -40.5 -81.9 17
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -40.5 -81.9 17
vertex -40.5 -81.9 -1
vertex -40.5 -80.3 -1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -40.5 -81.9 17
vertex -40.5 -80.3 -1
vertex -40.5 -80.3 17
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.7 1.9 0
vertex 25.6 -0.1 0
vertex 24.5 1.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.4 1.5 0
vertex 27.6 -0.8 0
vertex 25.6 -0.1 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.4 1.5 0
vertex 25.6 -0.1 0
vertex 26.7 1.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.5 2.7 0
vertex 24.5 1.7 0
vertex 24.5 3.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.5 2.7 0
vertex 26.7 1.9 0
vertex 24.5 1.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.2 1.5 0
vertex 29.6 -0.3 0
vertex 27.6 -0.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.2 1.5 0
vertex 27.6 -0.8 0
vertex 27.4 1.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.7 3.5 0
vertex 26.5 2.7 0
vertex 24.5 3.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.9 1.9 0
vertex 29.6 -0.3 0
vertex 28.2 1.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 25.6 5.5 0
vertex 26.7 3.5 0
vertex 24.5 3.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.4 3.9 0
vertex 26.7 3.5 0
vertex 25.6 5.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31 1.3 0
vertex 28.9 1.9 0
vertex 29.1 2.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31 1.3 0
vertex 29.6 -0.3 0
vertex 28.9 1.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.6 6.2 0
vertex 28.2 3.9 0
vertex 27.4 3.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.6 6.2 0
vertex 27.4 3.9 0
vertex 25.6 5.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31 4.1 0
vertex 29.1 2.7 0
vertex 28.9 3.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31 4.1 0
vertex 31 1.3 0
vertex 29.1 2.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.6 5.7 0
vertex 28.9 3.5 0
vertex 28.2 3.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.6 5.7 0
vertex 28.2 3.9 0
vertex 27.6 6.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29.6 5.7 0
vertex 31 4.1 0
vertex 28.9 3.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31 4.1 5.5
vertex 31.2 1.7 5.5
vertex 31 1.3 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 31 4.1 5.5
vertex 31.2 3.7 5.5
vertex 31.2 1.7 5.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.7 -73.8 0
vertex 44 -75.1 0
vertex 43.3 -73 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 46.4 -74.2 0
vertex 45.7 -76.3 0
vertex 44 -75.1 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 46.4 -74.2 0
vertex 44 -75.1 0
vertex 45.7 -73.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 -73 0
vertex 45.7 -73.8 0
vertex 43.3 -73 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.2 -74.2 0
vertex 47.9 -76.3 0
vertex 45.7 -76.3 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.2 -74.2 0
vertex 45.7 -76.3 0
vertex 46.4 -74.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.7 -72.2 0
vertex 43.3 -73 0
vertex 44 -70.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.7 -72.2 0
vertex 45.5 -73 0
vertex 43.3 -73 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 49.6 -75.1 0
vertex 47.2 -74.2 0
vertex 47.9 -73.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 49.6 -75.1 0
vertex 47.9 -76.3 0
vertex 47.2 -74.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 46.4 -71.8 0
vertex 45.7 -72.2 0
vertex 44 -70.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.7 -69.7 0
vertex 46.4 -71.8 0
vertex 44 -70.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 50.3 -73 0
vertex 47.9 -73.8 0
vertex 48.1 -73 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 50.3 -73 0
vertex 48.1 -73 0
vertex 47.9 -72.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 50.3 -73 0
vertex 49.6 -75.1 0
vertex 47.9 -73.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.9 -69.7 0
vertex 47.2 -71.8 0
vertex 46.4 -71.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.9 -69.7 0
vertex 46.4 -71.8 0
vertex 45.7 -69.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 49.6 -70.9 0
vertex 47.9 -72.2 0
vertex 47.2 -71.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 49.6 -70.9 0
vertex 50.3 -73 0
vertex 47.9 -72.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 49.6 -70.9 0
vertex 47.2 -71.8 0
vertex 47.9 -69.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27.9 1.5 0
vertex -28.6 -0.6 0
vertex -30.3 0.6 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27.9 1.5 0
vertex -30.3 0.6 0
vertex -28.6 1.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28.8 2.7 0
vertex -30.3 0.6 0
vertex -31 2.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28.8 2.7 0
vertex -28.6 1.9 0
vertex -30.3 0.6 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27.1 1.5 0
vertex -26.4 -0.6 0
vertex -28.6 -0.6 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -27.1 1.5 0
vertex -28.6 -0.6 0
vertex -27.9 1.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28.6 3.5 0
vertex -31 2.7 0
vertex -30.3 4.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28.6 3.5 0
vertex -28.8 2.7 0
vertex -31 2.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -24.7 0.6 0
vertex -27.1 1.5 0
vertex -26.4 1.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -24.7 0.6 0
vertex -26.4 -0.6 0
vertex -27.1 1.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.2 2.7 0
vertex -24.7 0.6 0
vertex -26.4 1.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28.6 6 0
vertex -27.9 3.9 0
vertex -28.6 3.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28.6 6 0
vertex -27.1 3.9 0
vertex -27.9 3.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -28.6 6 0
vertex -28.6 3.5 0
vertex -30.3 4.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -24 2.7 0
vertex -26.2 2.7 0
vertex -26.4 3.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -24 2.7 0
vertex -24.7 0.6 0
vertex -26.2 2.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.4 6 0
vertex -26.4 3.5 0
vertex -27.1 3.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.4 6 0
vertex -27.1 3.9 0
vertex -28.6 6 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -24.7 4.8 0
vertex -24 2.7 0
vertex -26.4 3.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -24.7 4.8 0
vertex -26.4 3.5 0
vertex -26.4 6 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.6 -73.8 0
vertex -47.6 -76.3 0
vertex -49.3 -75.1 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -46.9 -74.2 0
vertex -47.6 -76.3 0
vertex -47.6 -73.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.8 -73 0
vertex -49.3 -75.1 0
vertex -50 -73 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.8 -73 0
vertex -47.6 -73.8 0
vertex -49.3 -75.1 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -46.1 -74.2 0
vertex -45.4 -76.3 0
vertex -47.6 -76.3 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -46.1 -74.2 0
vertex -47.6 -76.3 0
vertex -46.9 -74.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.6 -72.2 0
vertex -50 -73 0
vertex -49.3 -70.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.6 -72.2 0
vertex -47.8 -73 0
vertex -50 -73 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -73.8 0
vertex -45.4 -76.3 0
vertex -46.1 -74.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -43.7 -75.1 0
vertex -45.4 -76.3 0
vertex -45.4 -73.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.6 -69.7 0
vertex -46.9 -71.8 0
vertex -47.6 -72.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -47.6 -69.7 0
vertex -47.6 -72.2 0
vertex -49.3 -70.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -43 -73 0
vertex -45.4 -73.8 0
vertex -45.2 -73 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -43 -73 0
vertex -43.7 -75.1 0
vertex -45.4 -73.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -69.7 0
vertex -46.1 -71.8 0
vertex -46.9 -71.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -69.7 0
vertex -45.4 -72.2 0
vertex -46.1 -71.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -69.7 0
vertex -46.9 -71.8 0
vertex -47.6 -69.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -43.7 -70.9 0
vertex -45.2 -73 0
vertex -45.4 -72.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -43.7 -70.9 0
vertex -43 -73 0
vertex -45.2 -73 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -43.7 -70.9 0
vertex -45.4 -72.2 0
vertex -45.4 -69.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26.7 3.5 11
vertex 26.7 1.9 11
vertex 26.5 2.7 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.4 3.9 11
vertex 27.4 1.5 11
vertex 26.7 1.9 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.4 3.9 11
vertex 26.7 1.9 11
vertex 26.7 3.5 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.2 3.9 11
vertex 28.2 1.5 11
vertex 27.4 1.5 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.2 3.9 11
vertex 27.4 1.5 11
vertex 27.4 3.9 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.9 3.5 11
vertex 28.9 1.9 11
vertex 28.2 1.5 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.9 3.5 11
vertex 29.1 2.7 11
vertex 28.9 1.9 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 28.9 3.5 11
vertex 28.2 1.5 11
vertex 28.2 3.9 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.9 -73.8 11
vertex 46.4 -74.2 11
vertex 45.7 -73.8 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.9 -73.8 11
vertex 47.2 -74.2 11
vertex 46.4 -74.2 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 48.1 -73 11
vertex 45.7 -73.8 11
vertex 45.5 -73 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 48.1 -73 11
vertex 47.9 -73.8 11
vertex 45.7 -73.8 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.2 -71.8 11
vertex 45.7 -72.2 11
vertex 46.4 -71.8 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.9 -72.2 11
vertex 45.5 -73 11
vertex 45.7 -72.2 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.9 -72.2 11
vertex 48.1 -73 11
vertex 45.5 -73 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47.9 -72.2 11
vertex 45.7 -72.2 11
vertex 47.2 -71.8 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.2 2.7 11
vertex -26.4 1.9 11
vertex -27.1 1.5 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.4 3.5 11
vertex -27.9 3.9 11
vertex -27.1 3.9 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.4 3.5 11
vertex -28.6 3.5 11
vertex -27.9 3.9 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.4 3.5 11
vertex -28.8 2.7 11
vertex -28.6 3.5 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.4 3.5 11
vertex -28.6 1.9 11
vertex -28.8 2.7 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.4 3.5 11
vertex -27.9 1.5 11
vertex -28.6 1.9 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.4 3.5 11
vertex -27.1 1.5 11
vertex -27.9 1.5 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26.4 3.5 11
vertex -26.2 2.7 11
vertex -27.1 1.5 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -73.8 11
vertex -46.9 -74.2 11
vertex -47.6 -73.8 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -73.8 11
vertex -46.1 -74.2 11
vertex -46.9 -74.2 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.2 -73 11
vertex -47.6 -73.8 11
vertex -47.8 -73 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.2 -73 11
vertex -45.4 -73.8 11
vertex -47.6 -73.8 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -72.2 11
vertex -46.9 -71.8 11
vertex -46.1 -71.8 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -72.2 11
vertex -47.6 -72.2 11
vertex -46.9 -71.8 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -72.2 11
vertex -47.8 -73 11
vertex -47.6 -72.2 11
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45.4 -72.2 11
vertex -45.2 -73 11
vertex -47.8 -73 11
endloop
endfacet
endsolid Scorpion
```

- [Scorpion_robot.stl](3D_files/Scorpion_robot.stl): the complete robot. Click it to open the interactive 3D viewer.
- [Scorpion_robot.glb](3D_files/Scorpion_robot.glb): the same model with colours, for Blender or Windows 3D Viewer.

| All around | From above, without the cover |
|:---:|:---:|
| <img src="images/robot_spin.gif" alt="Turning view of the robot" width="400"> | <img src="images/robot_top.png" alt="Robot seen from above" width="400"> |

## What is inside

<p align="center">
  <img src="images/robot_exploded.png" alt="Exploded view of the robot" width="80%">
</p>

| Part | Job |
|---|---|
| Arduino Nano | Reads the sensors and runs the PID control 500 times per second |
| QTR-8A sensor bar | 8 reflectance sensors that see the line |
| TB6612FNG module | Drives both motors |
| 2 × N20 metal gear motor with bracket | One for each wheel |
| 5 V regulator | Makes 5 V from the battery |
| LiPo battery | Power for the motors and the regulator. The BATTERY header is marked 7.4 V |
| Bluetooth module (BL header) | Tuning without a cable |
| Suction fan with ESC (optional) | Presses the robot onto the track. The sketch does not drive it yet. |

## Wiring

| Arduino pin | Connected to |
|---|---|
| A0 to A7 | QTR-8A sensors 1 to 8 |
| D10 | Driver AIN1, left motor speed (PWM) |
| D7 | Driver AIN2, left motor direction |
| D9 | Driver BIN1, right motor speed (PWM) |
| D8 | Driver BIN2, right motor direction |
| D0 (RX), D1 (TX) | Bluetooth module, 9600 baud |
| D13 | Calibration LED, also on the LEDON pin of the QTR header |
| D6 | Fan ESC signal (optional) |
| D2, D5 | Left encoder A and B (optional, not used by the sketch yet) |
| D3, D4 | Right encoder A and B (optional, not used by the sketch yet) |
| D11 | Left side sensor, or the push button through the JMP jumper (optional) |
| D12 | Right side sensor (optional) |
| 5V | 5 V from the regulator, shared with the sensors and the driver logic |

PWMA, PWMB and STBY of the driver are tied to 5 V. The battery goes straight to the driver pin VM, so check the polarity before you plug it in.

## PCB

| Top | Bottom |
|:---:|:---:|
| <img src="PCB/board_top.png" alt="Top side of the board" width="400"> | <img src="PCB/board_bottom.png" alt="Bottom side of the board" width="400"> |

Two layers, 101.6 × 86.4 mm, revision 2. It has eight M3 holes, all mirrored left to right:

| Hole | From the centre line | From the front edge |
|---|---|---|
| MH1, MH2 (front corners) | 27.65 mm left and right | 3.98 mm |
| MH3, MH4 (rear corners) | 46.65 mm left and right | 79.68 mm |
| MH5, MH6 (fan, front) | 15.56 mm left and right | 38.47 mm |
| MH7, MH8 (fan, rear) | 15.56 mm left and right | 69.59 mm |

The four fan holes sit on a 44 mm circle around the middle of the 35 mm fan opening, so all four legs of the fan holder can be screwed down. The first board had only three, and they were not centred on the opening.

Each hole is 3.2 mm wide and has a copper-free circle of 8 mm, so a 7 mm washer never touches a track. Both sides have a ground fill, and the battery tracks are 1.5 mm wide. The connections are the same as on the first board.

Everything is in the [PCB](PCB) folder:

- KiCad project: [schematic](PCB/scorpion_line.kicad_sch) and [board](PCB/scorpion_line.kicad_pcb)
- [scorpion_line_gerber.zip](PCB/scorpion_line_gerber.zip) for ordering
- [schematic.pdf](PCB/schematic.pdf) and the [list of connections](PCB/connections.md)
- [print_check_1to1.pdf](PCB/print_check_1to1.pdf): print it at 100 % and lay the parts on it before you order

## 3D printed parts

<p align="center">
  <img src="images/parts.png" alt="The 3D printed parts" width="80%">
</p>

| File | Size (mm) | What it is |
|---|---|---|
| [laardugui.stl](3D_files/parts/laardugui.stl) | Ø17 × 40 | The wheel, print two. The tyre goes over it |
| [Holhivch.stl](3D_files/parts/Holhivch.stl) | Ø10 × 9 | Bearing sleeve |
| [impeller_fan.stl](3D_files/parts/impeller_fan.stl) | Ø34 × 9 | Fan wheel with 5 blades |
| [impeller_base_1.stl](3D_files/parts/impeller_base_1.stl) | 50.4 × 50.4 × 14.2 | Fan motor holder with four legs |
| [impeller_base_2.stl](3D_files/parts/impeller_base_2.stl) | Ø19.7 × 9.5 | Hub for the fan |
| [suction_base.stl](3D_files/parts/suction_base.stl) | 46.2 × 48.5 × 0.6 | Thin plate under the board. `enclosure_base` replaces it |
| [enclosure_base.stl](3D_files/parts/enclosure_base.stl) | 101.6 × 86.4 × 3 | Bottom of the enclosure, with the air inlet for the fan |
| [enclosure_cover.stl](3D_files/parts/enclosure_cover.stl) | 106 × 90.8 × 25 | Top of the enclosure |
| [suction_cup_mount.stl](3D_files/parts/suction_cup_mount.stl) | 32.8 × 19.8 × 10.5 | Holds a suction cup, print four |

## Enclosure

The enclosure fits board revision 2. The first board has no mounting holes.

1. Fix the fan holder with three M3 countersunk screws from below, through the base and the board.
2. Put the cover on top and fix everything with four **M3 × 12 countersunk** screws from below. They cut their own thread in the cover, so do not overtighten them.

- **Print:** base with the flat side down, cover upside down, cup mount with the flat top down. No supports. Walls are 1.2 mm (base) and 1.6 mm (cover).
- **Under the board:** there is 1.8 mm of room, so cut the solder pins to 1.6 mm or shorter.
- **Ground clearance:** the base is 3 mm high. Check that your wheels lift the board at least 4 mm above the track, measured under the board.
- **Bluetooth, USB, button, regulator and battery** can all be reached with the cover on.

### Suction cups

<p align="center">
  <img src="images/suction_cups.png" alt="Robot standing on four suction cups" width="80%">
</p>

Four cups hold the robot on a table with the wheels in the air, for testing the motors. Use cups with a mushroom head: 30 mm cup, 14 mm head, 10 mm neck. Fix each mount with an **M3 × 16 countersunk** screw instead of the M3 × 12, press the cup into the round opening and slide it into the slot. Take the mounts off before driving.

To change a size, for example for another cup, edit [enclosure.py](3D_files/source/enclosure.py). The STEP files are in the same folder.

## Upload the code

1. Install the [Arduino IDE](https://www.arduino.cc/en/software).
2. In the Library Manager, install **QTRSensors** by Pololu.
3. Open `LineFollower/LineFollower.ino`.
4. Choose the board **Arduino Nano** and your port. If the upload fails, try the processor option **ATmega328P (Old Bootloader)**.
5. Unplug the Bluetooth module, because it shares the serial pins, then upload.

## Start

The robot follows a **white line on a black track**.

1. Put the sensor bar over the line and switch the power on.
2. The LED on the Nano lights up for 4 seconds. In that time, move the sensor bar left and right across the line, so every sensor sees both white and black.
3. When the LED goes off, the robot **drives off by itself**. Keep your hands clear, and send `r` to stop it.

## Commands

Send single letters at **9600 baud**, over USB or Bluetooth.

| Letter | What it does |
|:---:|---|
| `s` | Start |
| `r` | Stop |
| `p` `i` `D` | Choose Kp, Ki or Kd |
| `h` | Choose base speed and max speed |
| `c` | Choose min speed |
| `u` / `d` | Raise / lower the chosen value by one step |
| `l` | Preset: base 110, max 120, min -100 |
| `m` | Preset: base 140, max 150, min -100 |
| `x` / `k` | Start / stop printing the line error |

Example: `p`, `u`, `u` raises Kp by two steps, from 0.15 to 0.21.

| Value | Start value | One step |
|---|:---:|:---:|
| Kp | 0.15 | 0.03 |
| Ki | 0 | 0.0001 |
| Kd | 2.25 | 0.2 |
| Base / max speed | 90 / 200 | 5 |
| Min speed | 0 | 5 |

## Tuning

- **Kp first.** Raise it until the robot starts to wobble, then go back one step.
- **Then Kd.** Raise it to calm the wobble after curves.
- **Leave Ki at 0** at first. Use it only if the robot always runs a little to one side of the line.
- **Save good values in the sketch.** Values changed with commands are lost when the power goes off.

## Files

| Folder | What is in it |
|---|---|
| [LineFollower](LineFollower) | The robot code |
| [3D_files](3D_files) | The complete robot, as STL and with colours as GLB |
| [3D_files/parts](3D_files/parts) | The parts to print |
| [3D_files/source](3D_files/source) | Enclosure as STEP files and the script that makes it |
| [PCB](PCB) | KiCad project, Gerber zip, schematic |
| [images](images) | Pictures for this page |
