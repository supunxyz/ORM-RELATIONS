from sqlalchemy import String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped , mapped_column


class Base(DeclarativeBase):
    pass

class Teacher(Base):
    __tablename__ = "teachers"

    id: Mapped[int] = mapped_column(primary_key=True,index=True)
    name:Mapped[str] = mapped_column(String(255))
    email:Mapped[str] = mapped_column(String(255))

class Teacher_Profiles(Base):
    __tablename__ = "teacher_profiles"

    id:Mapped[int] = mapped_column(primary_key=True, index=True)
    qualification:Mapped[str] = mapped_column(String(300))
    department: Mapped[str] = mapped_column(String(250))
    office_number: Mapped[str] = mapped_column(str)
    bio: Mapped[str] = mapped_column(Text)