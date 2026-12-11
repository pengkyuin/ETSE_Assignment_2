def register_course(
    student_id,
    course_id,
    capacity,
    current_enrolment,
    existing_registrations,
):
    """Attempt to register a student for a course without using a database."""

    # Reject missing, empty, or whitespace-only IDs.
    if not student_id or (
        isinstance(student_id, str) and not student_id.strip()
    ):
        return {
            "success": False,
            "message": "Student ID is required.",
        }

    if not course_id or (
        isinstance(course_id, str) and not course_id.strip()
    ):
        return {
            "success": False,
            "message": "Course ID is required.",
        }

    # Validate the numeric values before comparing them.
    if (
        not isinstance(capacity, int)
        or isinstance(capacity, bool)
        or capacity < 0
    ):
        return {
            "success": False,
            "message": "Capacity must be a non-negative integer.",
        }

    if (
        not isinstance(current_enrolment, int)
        or isinstance(current_enrolment, bool)
        or current_enrolment < 0
    ):
        return {
            "success": False,
            "message": "Current enrolment must be a non-negative integer.",
        }

    # Existing registrations are expected to contain (student_id, course_id)
    # tuples, such as [("S001", "C101")].
    if (student_id, course_id) in existing_registrations:
        return {
            "success": False,
            "message": "Student is already registered for this course.",
        }

    # A course is full when enrolment is equal to or greater than capacity.
    if current_enrolment >= capacity:
        return {
            "success": False,
            "message": "Course is full.",
        }

    return {
        "success": True,
        "message": "Registration successful.",
        "student_id": student_id,
        "course_id": course_id,
    }


# Example call
existing_registrations = [("S001", "C101")]

result = register_course(
    student_id="S002",
    course_id="C101",
    capacity=30,
    current_enrolment=29,
    existing_registrations=existing_registrations,
)

print(result)