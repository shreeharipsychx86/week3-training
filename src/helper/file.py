import random
import string
from pathlib import Path


def get_file_name_and_extension(filename: str):
    return filename.split(".")


def validate_file_type(filenames: list[str], allowed_mime_types: list[str]):
    for filename in filenames:
        _, extension = get_file_name_and_extension(filename)

        if extension.lower() not in allowed_mime_types:
            return False

    return True


def get_file_upload_name(filename: str):
    random_string = "".join(
        random.choices(
            string.ascii_letters + string.digits,
            k=19,
        )
    )
    name, extension = get_file_name_and_extension(filename)
    extension = "." + extension
    new_file_name = name + random_string + extension
    return new_file_name


async def upload(file):
    filename = get_file_upload_name(file.filename)
    uploads_dir = Path("uploads")
    uploads_dir.mkdir(exist_ok=True)

    upload_file = uploads_dir.joinpath(filename)

    data = await file.read()

    with open(upload_file, "wb") as f:
        f.write(data)

    return upload_file
