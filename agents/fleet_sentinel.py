"""
OTHRYS Fleet Sentinel - Live vital checks for web services.
Monitors critical endpoints and validates privacy/legal compliance.
"""

import unittest
from unittest.mock import patch, MagicMock
import urllib.request
import urllib.error
import json
from datetime import datetime


class FleetSentinel:
    """Monitors fleet services for health and compliance."""

    def __init__(self):
        self.services = []
        self.results = []

    def add_service(self, name, url, vital_check=None):
        """Add a service to monitor."""
        self.services.append({
            'name': name,
            'url': url,
            'vital_check': vital_check or self.default_vital_check
        })

    def default_vital_check(self, url):
        """Default vital check - returns True if URL is accessible."""
        try:
            req = urllib.request.Request(url, method='GET')
            with urllib.request.urlopen(req, timeout=10) as response:
                return response.status == 200
        except Exception:
            return False

    def privacy_vital_check(self, url):
        """
        Privacy vital check - validates privacy policy is accessible.
        Returns True if privacy page returns 200, False otherwise.
        """
        try:
            req = urllib.request.Request(url, method='GET')
            with urllib.request.urlopen(req, timeout=10) as response:
                return response.status == 200
        except urllib.error.HTTPError as e:
            # Log the error but don't fail the check for privacy
            # Privacy pages may have different requirements
            return False
        except Exception:
            return False

    def run_vital_checks(self):
        """Run all vital checks and return results."""
        results = []
        for service in self.services:
            result = {
                'service': service['name'],
                'url': service['url'],
                'passed': service['vital_check'](service['url']),
                'timestamp': datetime.utcnow().isoformat() + 'Z'
            }
            results.append(result)
        self.results = results
        return results

    def get_failed_checks(self):
        """Return list of failed vital checks."""
        return [r for r in self.results if not r['passed']]


class TestFleetSentinel(unittest.TestCase):
    """Test suite for FleetSentinel."""

    def setUp(self):
        self.sentinel = FleetSentinel()

    @patch('urllib.request.urlopen')
    def test_default_vital_check_success(self, mock_urlopen):
        """Test default vital check passes on 200 response."""
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        result = self.sentinel.default_vital_check('https://example.com')
        self.assertTrue(result)

    @patch('urllib.request.urlopen')
    def test_default_vital_check_failure(self, mock_urlopen):
        """Test default vital check fails on non-200 response."""
        mock_response = MagicMock()
        mock_response.status = 404
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        result = self.sentinel.default_vital_check('https://example.com')
        self.assertFalse(result)

    @patch('urllib.request.urlopen')
    def test_privacy_vital_check_success(self, mock_urlopen):
        """Test privacy vital check passes on 200 response."""
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        result = self.sentinel.privacy_vital_check('https://othrys.be/legal/privacy')
        self.assertTrue(result)

    @patch('urllib.request.urlopen')
    def test_privacy_vital_check_402_payment_required(self, mock_urlopen):
        """Test privacy vital check handles 402 Payment Required gracefully."""
        mock_urlopen.side_effect = urllib.error.HTTPError(
            'https://othrys.be/legal/privacy', 402, 'Payment Required', {}, None
        )

        result = self.sentinel.privacy_vital_check('https://othrys.be/legal/privacy')
        # Privacy check should fail gracefully on 402
        self.assertFalse(result)

    @patch('urllib.request.urlopen')
    def test_privacy_vital_check_timeout(self, mock_urlopen):
        """Test privacy vital check handles timeout gracefully."""
        mock_urlopen.side_effect = TimeoutError('Connection timed out')

        result = self.sentinel.privacy_vital_check('https://othrys.be/legal/privacy')
        self.assertFalse(result)

    @patch('urllib.request.urlopen')
    def test_add_service(self, mock_urlopen):
        """Test adding a service to monitor."""
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        self.sentinel.add_service('test-service', 'https://example.com')
        self.assertEqual(len(self.sentinel.services), 1)
        self.assertEqual(self.sentinel.services[0]['name'], 'test-service')

    @patch('urllib.request.urlopen')
    def test_run_vital_checks(self, mock_urlopen):
        """Test running all vital checks."""
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        self.sentinel.add_service('service1', 'https://example1.com')
        self.sentinel.add_service('service2', 'https://example2.com')

        results = self.sentinel.run_vital_checks()
        self.assertEqual(len(results), 2)
        for result in results:
            self.assertTrue(result['passed'])

    @patch('urllib.request.urlopen')
    def test_get_failed_checks(self, mock_urlopen):
        """Test getting failed checks."""
        mock_response = MagicMock()
        mock_response.status = 404
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response

        self.sentinel.add_service('failing-service', 'https://example.com')
        self.sentinel.run_vital_checks()

        failed = self.sentinel.get_failed_checks()
        self.assertEqual(len(failed), 1)
        self.assertEqual(failed[0]['service'], 'failing-service')


def check_webptopng_privacy():
    """
    Check privacy compliance for WebP to PNG/JPG Converter.
    Returns True if privacy policy is accessible, False otherwise.
    """
    sentinel = FleetSentinel()
    sentinel.add_service(
        'WebP & AVIF to PNG/JPG Converter',
        'https://webptopng.othrys.be/',
        vital_check=sentinel.privacy_vital_check
    )
    sentinel.add_service(
        'Privacy Policy',
        'https://othrys.be/legal/privacy',
        vital_check=sentinel.privacy_vital_check
    )
    results = sentinel.run_vital_checks()
    return all(r['passed'] for r in results)


if __name__ == '__main__':
    unittest.main()
