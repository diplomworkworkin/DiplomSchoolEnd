from sqlalchemy.orm import Session

from app.models.database import (
    AcademicClass,
    Classroom,
    Lesson,
    Subject,
    Teacher,
    User,
    UserRole,
    Workload,
)

SUBJECT_TRANSLATIONS = {
    "Mathematics": "Математика",
    "Russian Language": "Русский язык",
    "Physics": "Физика",
    "History": "История",
}

CLASSROOM_TYPE_TRANSLATIONS = {
    "Regular": "Обычный",
    "Laboratory": "Лаборатория",
}

CLASSROOM_NUMBER_TRANSLATIONS = {
    "LAB1": "ЛАБ1",
}

TEACHER_TRANSLATIONS = {
    "Anna Petrova": "Анна Петрова",
    "Ivan Sidorov": "Иван Сидоров",
    "Sergey Orlov": "Сергей Орлов",
    "Elena Morozova": "Елена Морозова",
}

USER_FULL_NAME_TRANSLATIONS = {
    "System Administrator": "Системный администратор",
    "Maksim Ivanov": "Максим Иванов",
    "Olga Smirnova": "Ольга Смирнова",
    **TEACHER_TRANSLATIONS,
}


def seed_database(db: Session) -> None:
    # Keep existing installations in sync with the localized seed names.
    if db.query(Subject).first() is not None:
        localize_existing_seed_data(db)
        return

    subjects = [
        Subject(Name="Математика"),
        Subject(Name="Русский язык"),
        Subject(Name="Физика"),
        Subject(Name="История"),
    ]
    db.add_all(subjects)
    db.flush()

    classrooms = [
        Classroom(Number="101", Capacity=30, Type="Обычный"),
        Classroom(Number="202", Capacity=28, Type="Обычный"),
        Classroom(Number="ЛАБ1", Capacity=20, Type="Лаборатория"),
    ]
    db.add_all(classrooms)
    db.flush()

    teachers = [
        Teacher(
            FullName="Анна Петрова",
            SubjectId=subjects[0].Id,
            ClassroomId=classrooms[0].Id,
        ),
        Teacher(
            FullName="Иван Сидоров",
            SubjectId=subjects[1].Id,
            ClassroomId=classrooms[1].Id,
        ),
        Teacher(
            FullName="Сергей Орлов",
            SubjectId=subjects[2].Id,
            ClassroomId=classrooms[2].Id,
        ),
        Teacher(
            FullName="Елена Морозова",
            SubjectId=subjects[3].Id,
            ClassroomId=classrooms[0].Id,
        ),
    ]
    db.add_all(teachers)
    db.flush()

    academic_classes = [
        AcademicClass(
            Name="7A",
            StudentCount=26,
            Shift=1,
            CuratorTeacherId=teachers[0].Id,
        ),
        AcademicClass(
            Name="8B",
            StudentCount=24,
            Shift=1,
            CuratorTeacherId=teachers[1].Id,
        ),
        AcademicClass(
            Name="9C",
            StudentCount=22,
            Shift=2,
            CuratorTeacherId=teachers[2].Id,
        ),
    ]
    db.add_all(academic_classes)
    db.flush()

    workloads = [
        Workload(
            TeacherId=teachers[0].Id,
            SubjectId=subjects[0].Id,
            AcademicClassId=academic_classes[0].Id,
            HoursPerWeek=5,
        ),
        Workload(
            TeacherId=teachers[1].Id,
            SubjectId=subjects[1].Id,
            AcademicClassId=academic_classes[1].Id,
            HoursPerWeek=5,
        ),
        Workload(
            TeacherId=teachers[2].Id,
            SubjectId=subjects[2].Id,
            AcademicClassId=academic_classes[2].Id,
            HoursPerWeek=4,
        ),
        Workload(
            TeacherId=teachers[3].Id,
            SubjectId=subjects[3].Id,
            AcademicClassId=academic_classes[0].Id,
            HoursPerWeek=3,
        ),
    ]
    db.add_all(workloads)
    db.flush()

    lessons = [
        Lesson(
            DayOfWeek=1,
            LessonIndex=1,
            TeacherId=teachers[0].Id,
            SubjectId=subjects[0].Id,
            AcademicClassId=academic_classes[0].Id,
            ClassroomId=classrooms[0].Id,
        ),
        Lesson(
            DayOfWeek=1,
            LessonIndex=2,
            TeacherId=teachers[3].Id,
            SubjectId=subjects[3].Id,
            AcademicClassId=academic_classes[0].Id,
            ClassroomId=classrooms[0].Id,
        ),
        Lesson(
            DayOfWeek=1,
            LessonIndex=1,
            TeacherId=teachers[1].Id,
            SubjectId=subjects[1].Id,
            AcademicClassId=academic_classes[1].Id,
            ClassroomId=classrooms[1].Id,
        ),
        Lesson(
            DayOfWeek=1,
            LessonIndex=2,
            TeacherId=teachers[1].Id,
            SubjectId=subjects[1].Id,
            AcademicClassId=academic_classes[1].Id,
            ClassroomId=classrooms[1].Id,
        ),
        Lesson(
            DayOfWeek=1,
            LessonIndex=1,
            TeacherId=teachers[2].Id,
            SubjectId=subjects[2].Id,
            AcademicClassId=academic_classes[2].Id,
            ClassroomId=classrooms[2].Id,
        ),
        Lesson(
            DayOfWeek=2,
            LessonIndex=1,
            TeacherId=teachers[0].Id,
            SubjectId=subjects[0].Id,
            AcademicClassId=academic_classes[1].Id,
            ClassroomId=classrooms[0].Id,
        ),
    ]
    db.add_all(lessons)
    db.flush()

    users = [
        User(
            Username="admin",
            Password="admin123",
            FullName="Системный администратор",
            Role=int(UserRole.Admin),
        ),
        User(
            Username="teacher.petrova",
            Password="teacher123",
            FullName=teachers[0].FullName,
            Role=int(UserRole.Teacher),
            TeacherId=teachers[0].Id,
        ),
        User(
            Username="teacher.sidorov",
            Password="teacher123",
            FullName=teachers[1].FullName,
            Role=int(UserRole.Teacher),
            TeacherId=teachers[1].Id,
        ),
        User(
            Username="student.7a",
            Password="student123",
            FullName="Максим Иванов",
            Role=int(UserRole.Student),
            AcademicClassId=academic_classes[0].Id,
        ),
        User(
            Username="student.8b",
            Password="student123",
            FullName="Ольга Смирнова",
            Role=int(UserRole.Student),
            AcademicClassId=academic_classes[1].Id,
        ),
    ]
    db.add_all(users)
    db.commit()


def localize_existing_seed_data(db: Session) -> None:
    changed = False
    changed |= translate_field_values(db, Subject, "Name", SUBJECT_TRANSLATIONS)
    changed |= translate_field_values(db, Classroom, "Type", CLASSROOM_TYPE_TRANSLATIONS)
    changed |= translate_field_values(db, Classroom, "Number", CLASSROOM_NUMBER_TRANSLATIONS)
    changed |= translate_field_values(db, Teacher, "FullName", TEACHER_TRANSLATIONS)
    changed |= translate_field_values(db, User, "FullName", USER_FULL_NAME_TRANSLATIONS)

    if changed:
        db.commit()


def translate_field_values(db: Session, model, field_name: str, translations: dict[str, str]) -> bool:
    changed = False

    for entity in db.query(model).all():
        current_value = getattr(entity, field_name, None)
        translated_value = translations.get(current_value)
        if translated_value is not None and translated_value != current_value:
            setattr(entity, field_name, translated_value)
            changed = True

    return changed
