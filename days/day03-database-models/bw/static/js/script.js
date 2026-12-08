// Gallery grid buttons: full width, two columns or four columns.
//
// Day 1 fix: this file is loaded on EVERY page, but only the gallery has
// #galleryContainer. Before, every other page stopped with an error in the
// console ("Cannot read properties of null"). Now we check first.

const galleryContainer = document.getElementById("galleryContainer");

if (galleryContainer) {
  const nodes = galleryContainer.getElementsByClassName("columnGallery");

  // Set every column to the same width
  function setColumns(width) {
    for (let i = 0; i < nodes.length; i++) {
      nodes[i].style.flex = width;
    }
  }

  // These names are used by onclick="one()" etc. in gallery.html
  window.one = () => setColumns("100%");
  window.two = () => setColumns("50%");
  window.four = () => setColumns("25%");

  // Highlight the button that was clicked
  const buttons = document.querySelectorAll("#myHeader .btngrid");
  buttons.forEach((button) => {
    button.addEventListener("click", () => {
      buttons.forEach((b) => b.classList.remove("active"));
      button.classList.add("active");
    });
  });
}
