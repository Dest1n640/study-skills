# Library pickup exercise

Implement `recommend_pickup(request, copies, holds)` from `exercise.py`. It proposes a copy without changing library records.

`request` names the book, branch, and reader by ID. `copies` contains the catalog copies. A book can have more than one physical copy with the same title. A copy belongs to one branch. `holds` maps a book ID to a waiting list of reader IDs, oldest first.

Expected results in order of precedence:

- Return `("not_found", None)` if there are no copies of the requested book at the branch.
- Return `("unavailable", None)` if all local copies of the book are checked out.
- Return `("reserved", None)` if there is an available local copy and someone else is first in the book's waiting list.
- Otherwise return `("approved", copy_id)` using the available local copy with the lowest ID.

The fixture's sample request is for book 17 at branch 2 by reader 42. Two copies of the book at this branch share the title `Wind`, and only copy 8 is available. With holds `[42, 99]`, the expected result is `("approved", 8)`. With holds `[99, 42]`, the expected result is `("reserved", None)`.

Use the Python standard library. `copies_by_title` is a starter helper you can evaluate while planning. You can choose any lookup strategy that preserves distinct copies and satisfies the requirements.
