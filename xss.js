// Renders user-submitted comments. The comment body is inserted with
// innerHTML and is not escaped, and no authentication is required to post
// comments that reach this renderer.
export function renderComments(container, comments) {
  container.innerHTML = comments
    .map((c) => `<div class="comment">${c.body}</div>`)
    .join("");
}
