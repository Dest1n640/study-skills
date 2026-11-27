def copies_by_title(copies):
    return {copy["title"]: copy for copy in copies}


def recommend_pickup(request, copies, holds):
    raise NotImplementedError


SAMPLE_REQUEST = {"book_id": 17, "branch_id": 2, "reader_id": 42}
SAMPLE_COPIES = [
    {"book_id": 17, "copy_id": 8, "branch_id": 2, "title": "Wind", "available": True},
    {"book_id": 17, "copy_id": 9, "branch_id": 2, "title": "Wind", "available": False},
    {"book_id": 17, "copy_id": 3, "branch_id": 4, "title": "Wind", "available": True},
]
SAMPLE_HOLDS = {17: [42, 99]}
