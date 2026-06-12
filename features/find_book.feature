Feature: Find book by identifier
  As an API user
  I want to search for a book using its ID
  To obtain its complete details

  Scenario: Find an existing book in the system
    Given the repository contains the book "OL123W" with title "Diseño Guiado por el Dominio"
    When I request the book with the identifier "OL123W"
    Then the system should return the book successfully
    And the title of the book should be "Diseño Guiado por el Dominio"