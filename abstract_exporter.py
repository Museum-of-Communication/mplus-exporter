from abc import ABC, abstractmethod
import os
from dotenv import load_dotenv
from s3client import S3Client
from mpluspy import MPlusClient

load_dotenv()


class AbstractExporter(ABC):

    def __init__(self):
        self.s3 = S3Client(
            os.getenv("do-region-name"),
            os.getenv("do-endpoint-url"),
            os.getenv("do-access-key"),
            os.getenv("do-secret-key"),
            os.getenv("do-bucket-name"),
        )
        mplus_auth = (os.getenv("mplus-user"), os.getenv("mplus-pass"))
        self.mplus = MPlusClient("config/mplus.yml", auth=mplus_auth)

    @abstractmethod
    def run_export(self):
        pass
