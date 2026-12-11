def test_unregister_removes_all_matching_entries_only_from_selected_activity(
    client, activities
):
    # Arrange
    email = "student@example.com"
    activities["Chess Club"]["participants"].append(email)
    activities["Art Club"]["participants"].append(email)

    # Act
    response = client.delete(
        "/activities/Chess%20Club/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Unregistered {email} from Chess Club"}
    assert activities["Chess Club"]["participants"] == []
    assert activities["Art Club"]["participants"] == [email]


def test_unregister_returns_not_found_for_unknown_activity(client, activities):
    # Arrange
    path = "/activities/Unknown/signup"
    email = "missing@example.com"

    # Act
    response = client.delete(path, params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}
    assert activities["Chess Club"]["participants"] == ["student@example.com"]


def test_unregister_returns_not_found_for_missing_participant(client, activities):
    # Arrange
    path = "/activities/Chess%20Club/signup"
    email = "missing@example.com"

    # Act
    response = client.delete(
        path,
        params={"email": email},
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Student is not signed up"}
    assert activities["Chess Club"]["participants"] == ["student@example.com"]
