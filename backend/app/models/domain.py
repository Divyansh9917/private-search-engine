from sqlalchemy import String,Integer,Boolean,DateTime
from sqlalchemy.orm import Mapped,mapped_column,relationship
from datetime import datetime,timezone
from app.database.connection import Base

class Domain(Base):
    __tablename__="domains"
    id:Mapped[int]=mapped_column(primary_key=True,index=True)
    domain: Mapped[str]=mapped_column(
        String(255),unique=True,nullable=False
    )
    crawl_delay:Mapped[int]=mapped_column(Integer,default=5)
    max_pages:Mapped[int]=mapped_column(Integer,default=100)
    enabled:Mapped[bool]=mapped_column(Boolean,default=True)

    last_crawled_at:Mapped[datetime | None]=mapped_column(
        DateTime(timezone=True),nullable=True
    )

    urls=relationship("URL",back_populates="domain")
