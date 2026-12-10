from fastapi import APIRouter, HTTPException, UploadFile, status

from config import config
from helper.file import FileHelper
from ingestion.ingester import Ingester
from logger import get_logger
from schema.models import InvoiceIngestResponse, InvoiceUploadResponse

router = APIRouter()

logger = get_logger(__name__)


@router.post("/upload", response_model=InvoiceUploadResponse)
async def upload_invoice(files: list[UploadFile]):
    file_helper = FileHelper()

    if not files:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Upload a file"
        )

    is_valid_file = file_helper.validate_file_type(
        filenames=[file.filename for file in files],
        allowed_mime_types=config.allowed_mime_types,
    )

    if not is_valid_file:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type. Only following file types are supported: {config.allowed_mime_types}",
        )

    filenames = []

    for file in files:
        if file.filename.strip() == "":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid file name"
            )

        # filename = get_file_upload_name(file.filename)
        # uploads_dir = Path("uploads")
        # uploads_dir.mkdir(exist_ok=True)

        # upload_file = uploads_dir.joinpath(filename)

        # data = await file.read()

        # with open(upload_file, "wb") as f:
        #     f.write(data)

        upload_file = await file_helper.upload(file)

        filenames.append(str(upload_file))

    return {"filenames": filenames}


@router.post("/ingest", response_model=InvoiceIngestResponse)
async def ingest_invoice(files: list[UploadFile]):

    file_helper = FileHelper()


    if not files:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Upload a file"
        )

    is_valid_file = file_helper.validate_file_type(
        filenames=[file.filename for file in files],
        allowed_mime_types=config.allowed_mime_types,
    )

    if not is_valid_file:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type. Only following file types are supported: {config.allowed_mime_types}",
        )

    filenames = []

    for file in files:
        if file.filename.strip() == "":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid file name"
            )

        upload_file = await file_helper.upload(file)

        filenames.append(str(upload_file))


    ingester = Ingester()
    ingested_files = ingester.ingest(filenames)
    logger.info("%s", ingested_files)
    return {"uploads": ingested_files}
