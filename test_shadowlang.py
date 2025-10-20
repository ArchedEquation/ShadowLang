"""
Test suite for ShadowLang system
Run: python test_shadowlang.py
"""
import sys
from shadowlang_pipeline import ShadowLangPipeline


def test_basic_encoding():
    """Test basic encode/decode cycle"""
    print("Test 1: Basic Encoding/Decoding")
    print("-" * 50)
    
    password = "test_password_123"
    secret = "Hello, this is a secret message!"
    cover = "The weather forecast indicates sunny conditions for the weekend. Perfect opportunity for outdoor activities."
    
    pipeline = ShadowLangPipeline(password)
    
    # Encode
    print(f"Secret: {secret}")
    print(f"Cover text length: {len(cover)} chars")
    
    stego = pipeline.encode(secret, cover)
    print(f"✓ Encoded successfully")
    print(f"Stego text length: {len(stego)} chars")
    
    # Decode
    recovered = pipeline.decode(stego)
    print(f"Recovered: {recovered}")
    
    # Verify
    if recovered == secret:
        print("✅ TEST PASSED: Message recovered exactly!\n")
        return True
    else:
        print("❌ TEST FAILED: Message mismatch!\n")
        return False


def test_special_characters():
    """Test with special characters"""
    print("Test 2: Special Characters")
    print("-" * 50)
    
    password = "pass123"
    secret = "Special: !@#$%^&*() 123 ABC"
    cover = "Technology continues to advance rapidly. New innovations emerge daily."
    
    pipeline = ShadowLangPipeline(password)
    
    stego = pipeline.encode(secret, cover)
    recovered = pipeline.decode(stego)
    
    print(f"Secret: {secret}")
    print(f"Recovered: {recovered}")
    
    if recovered == secret:
        print("✅ TEST PASSED: Special characters handled!\n")
        return True
    else:
        print("❌ TEST FAILED: Special character issue!\n")
        return False


def test_long_message():
    """Test with longer message"""
    print("Test 3: Long Message")
    print("-" * 50)
    
    password = "longtest"
    secret = "This is a much longer secret message that contains multiple sentences. It should still be recoverable with perfect accuracy."
    cover = "The research paper discusses various methodologies for data analysis. Researchers have developed new techniques for processing information efficiently. These advances will benefit many industries."
    
    pipeline = ShadowLangPipeline(password)
    
    stego = pipeline.encode(secret, cover)
    recovered = pipeline.decode(stego)
    
    print(f"Secret length: {len(secret)} chars")
    print(f"Recovered length: {len(recovered)} chars")
    
    if recovered == secret:
        print("✅ TEST PASSED: Long message recovered!\n")
        return True
    else:
        print("❌ TEST FAILED: Long message issue!\n")
        return False


def test_wrong_password():
    """Test decoding with wrong password"""
    print("Test 4: Wrong Password")
    print("-" * 50)
    
    correct_password = "correct123"
    wrong_password = "wrong456"
    secret = "Secret message"
    cover = "Normal looking text here."
    
    # Encode with correct password
    pipeline1 = ShadowLangPipeline(correct_password)
    stego = pipeline1.encode(secret, cover)
    
    # Try decode with wrong password
    pipeline2 = ShadowLangPipeline(wrong_password)
    
    try:
        recovered = pipeline2.decode(stego)
        if recovered == secret:
            print("❌ TEST FAILED: Wrong password succeeded!\n")
            return False
        else:
            print("✅ TEST PASSED: Wrong password produced different result!\n")
            return True
    except Exception as e:
        print(f"✅ TEST PASSED: Wrong password raised error (expected)\n")
        return True


def test_empty_message():
    """Test with empty message"""
    print("Test 5: Empty Message Handling")
    print("-" * 50)
    
    password = "pass"
    secret = ""
    cover = "Some cover text."
    
    pipeline = ShadowLangPipeline(password)
    
    try:
        stego = pipeline.encode(secret, cover)
        recovered = pipeline.decode(stego)
        
        if recovered == secret:
            print("✅ TEST PASSED: Empty message handled!\n")
            return True
        else:
            print("❌ TEST FAILED: Empty message issue!\n")
            return False
    except Exception as e:
        print(f"⚠️  Warning: Empty message raised error: {e}\n")
        return True


def test_verification():
    """Test built-in verification"""
    print("Test 6: Verification Function")
    print("-" * 50)
    
    password = "verify123"
    secret = "Verification test message"
    cover = "This is cover text for verification testing purposes."
    
    pipeline = ShadowLangPipeline(password)
    result = pipeline.verify_encoding(secret, cover)
    
    print(f"Verification result: {result['success']}")
    print(f"Match: {result['match']}")
    
    if result['success'] and result['match']:
        print("✅ TEST PASSED: Verification works!\n")
        return True
    else:
        print("❌ TEST FAILED: Verification failed!\n")
        return False


def run_all_tests():
    """Run all tests and report results"""
    print("=" * 50)
    print("ShadowLang Test Suite")
    print("=" * 50)
    print()
    
    tests = [
        test_basic_encoding,
        test_special_characters,
        test_long_message,
        test_wrong_password,
        test_empty_message,
        test_verification
    ]
    
    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"❌ TEST ERROR: {e}\n")
            results.append(False)
    
    # Summary
    print("=" * 50)
    print("Test Summary")
    print("=" * 50)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    print(f"Failed: {total - passed}/{total}")
    
    if passed == total:
        print("\n🎉 All tests passed!")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(run_all_tests())