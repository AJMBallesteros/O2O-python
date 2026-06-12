Feature: Book search error handling
  As an API user
  I want the system to handle external network failures gracefully
  To know when the external service is unavailable

  Scenario: External API is down when searching for a book
    Given the OpenLibrary API is down and not responding
    When I request the book with the identifier "OL123W" during an outage
    Then the system should raise a network error