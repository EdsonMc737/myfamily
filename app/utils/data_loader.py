import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

JSON_FILE = os.path.join(
    BASE_DIR,
    "static",
    "data",
    "data.json"
)

FAMILY_DIR = os.path.join(
    BASE_DIR,
    "static",
    "img"
)


def get_people():
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def get_image_path(folder_name, image_type):

    folder = os.path.join(
        FAMILY_DIR,
        "family",
        folder_name,
        "profile" if image_type == "avatar" else "covers"
    )

    # Evita erro caso a pasta não exista
    if not os.path.isdir(folder):
        print(f"Pasta não encontrada: {folder}")
        return None

    for file in os.listdir(folder):

        if file.lower().endswith(
            (".png", ".jpg", ".jpeg", ".webp")
        ):

            return (
                f"/static/img/family/{folder_name}/"
                f"{'profile' if image_type == 'avatar' else 'covers'}/"
                f"{file}"
            )

    return None


def get_gallery(folder_name):

    photos = []

    gallery_folder = os.path.join(
        FAMILY_DIR,
        "family",
        folder_name,
        "fotos"
    )

    if not os.path.isdir(gallery_folder):
        print(f"Galeria não encontrada: {gallery_folder}")
        return photos

    for file in sorted(os.listdir(gallery_folder)):

        if file.lower().endswith(
            (".jpg", ".jpeg", ".png", ".webp")
        ):

            photos.append(
                f"/static/img/family/{folder_name}/fotos/{file}"
            )

    return photos


def get_person(person_id):

    people = get_people()

    person = next(
        (
            p
            for p in people
            if p["id"] == person_id
        ),
        None
    )

    if not person:
        return None

    folder_name = person.get("pasta")

    if folder_name:

        person["avatar"] = get_image_path(
            folder_name,
            "avatar"
        )

        person["cover"] = get_image_path(
            folder_name,
            "cover"
        )

        person["gallery"] = get_gallery(
            folder_name
        )

    return person