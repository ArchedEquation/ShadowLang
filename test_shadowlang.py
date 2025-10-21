"""
Test suite for ShadowLang system with multiple encoding methods
Run: python test_shadowlang.py
"""
import sys
from shadowlang_pipeline import ShadowLangPipeline


def test_zero_width_encoding():
    """Test zero-width character encoding"""
    print("Test 1: Zero-Width Encoding")
    print("-" * 50)
    
    password = "test_password_123"
    secret = "Hello, this is a secret message!"
    cover = "The weather forecast indicates sunny conditions for the weekend. Perfect opportunity for outdoor activities."
    
    pipeline = ShadowLangPipeline(password, method='zero-width')
    
    print(f"Method: Zero-Width Characters")
    print(f"Secret: {secret}")
    print(f"Cover text length: {len(cover)} chars")
    
    stego = pipeline.encode(secret, cover)
    print(f"✓ Encoded successfully")
    
    recovered = pipeline.decode(stego)
    print(f"Recovered: {recovered}")
    
    if recovered == secret:
        print("✅ TEST PASSED: Zero-width encoding works!\n")
        return True
    else:
        print("❌ TEST FAILED: Zero-width encoding failed!\n")
        return False


def test_whitespace_encoding():
    """Test whitespace encoding"""
    print("Test 2: Whitespace Encoding")
    print("-" * 50)
    
    password = "test_pass_456"
    secret = "Hi"  # Short message for whitespace method
    cover = "The quick brown fox jumps over the lazy dog every single day in the park"
    
    pipeline = ShadowLangPipeline(password, method='whitespace')
    
    print(f"Method: Whitespace Encoding")
    print(f"Secret: {secret}")
    print(f"Cover has {len(cover.split())} words")
    
    stego = pipeline.encode(secret, cover)
    print(f"✓ Encoded successfully")
    
    recovered = pipeline.decode(stego)
    print(f"Recovered: {recovered}")
    
    if recovered == secret:
        print("✅ TEST PASSED: Whitespace encoding works!\n")
        return True
    else:
        print(f"❌ TEST FAILED: Expected '{secret}', got '{recovered}'\n")
        return False


def test_synonym_encoding():
    """Test synonym substitution encoding"""
    print("Test 3: Synonym Substitution Encoding")
    print("-" * 50)
    
    password = "synonym_test"
    secret = "Hi"
    cover = "The weather is good today and fast progress is important for this project"
    
    pipeline = ShadowLangPipeline(password, method='synonym')
    
    print(f"Method: Synonym Substitution")
    print(f"Secret: {secret}")
    print(f"Cover: {cover}")
    
    stego = pipeline.encode(secret, cover)
    print(f"✓ Encoded successfully")
    print(f"Stego: {stego}")
    
    # Synonym method requires original cover text
    recovered = pipeline.decode(stego, cover)
    print(f"Recovered: {recovered}")
    
    if recovered == secret:
        print("✅ TEST PASSED: Synonym encoding works!\n")
        return True
    else:
        print("❌ TEST FAILED: Synonym encoding failed!\n")
        return False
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
    print("Test 4: Special Characters (Zero-Width)")
    print("-" * 50)
    
    password = "pass123"
    secret = "Special: !@#$%^&*() 123 ABC"
    cover = "Technology continues to advance rapidly. New innovations emerge daily."
    
    pipeline = ShadowLangPipeline(password, method='zero-width')
    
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
    print("Test 5: Long Message")
    print("-" * 50)
    
    password = "longtest"
    secret = "This is a much longer secret message that contains multiple sentences. It should still be recoverable with perfect accuracy."
    cover = "The research paper discusses various methodologies for data analysis. Researchers have developed new techniques for processing information efficiently. These advances will benefit many industries."
    
    pipeline = ShadowLangPipeline(password, method='zero-width')
    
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
    print("Test 6: Wrong Password")
    print("-" * 50)
    
    correct_password = "correct123"
    wrong_password = "wrong456"
    secret = "Secret message"
    cover = "Normal looking text here."
    
    # Encode with correct password
    pipeline1 = ShadowLangPipeline(correct_password, method='zero-width')
    stego = pipeline1.encode(secret, cover)
    
    # Try decode with wrong password
    pipeline2 = ShadowLangPipeline(wrong_password, method='zero-width')
    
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
    print("Test 7: Empty Message Handling")
    print("-" * 50)
    
    password = "pass"
    secret = ""
    cover = "Some cover text."
    
    pipeline = ShadowLangPipeline(password, method='zero-width')
    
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
    print("Test 8: Verification Function")
    print("-" * 50)
    
    password = "verify123"
    secret = "Verification test message"
    cover = "This is cover text for verification testing purposes."
    
    pipeline = ShadowLangPipeline(password, method='zero-width')
    result = pipeline.verify_encoding(secret, cover)
    
    print(f"Verification result: {result['success']}")
    print(f"Match: {result['match']}")
    
    if result['success'] and result['match']:
        print("✅ TEST PASSED: Verification works!\n")
        return True
    else:
        print("❌ TEST FAILED: Verification failed!\n")
        return False


def test_method_switching():
    """Test switching between methods"""
    print("Test 9: Method Switching")
    print("-" * 50)
    
    password = "switch_test"
    secret = "Test"
    cover = "The good weather is fast and important today"
    
    pipeline = ShadowLangPipeline(password, method='zero-width')
    
    # Test zero-width
    stego1 = pipeline.encode(secret, cover)
    recovered1 = pipeline.decode(stego1)
    
    # Switch to whitespace
    pipeline.change_method('whitespace')
    stego2 = pipeline.encode(secret, cover)
    recovered2 = pipeline.decode(stego2)
    
    # Switch to synonym
    pipeline.change_method('synonym')
    stego3 = pipeline.encode(secret, cover)
    recovered3 = pipeline.decode(stego3, cover)
    
    all_match = (recovered1 == secret and recovered2 == secret and recovered3 == secret)
    
    if all_match:
        print("✅ TEST PASSED: All methods work!\n")
        return True
    else:
        print(f"❌ TEST FAILED: Zero-width: {recovered1 == secret}, Whitespace: {recovered2 == secret}, Synonym: {recovered3 == secret}\n")
        return False
        return False


def run_all_tests():
    """Run all tests and report results"""
    print("=" * 50)
    print("ShadowLang Test Suite - Multi-Method Edition")
    print("=" * 50)
    print()
    
    tests = [
        test_zero_width_encoding,
        test_whitespace_encoding,
        test_synonym_encoding,
        test_special_characters,
        test_long_message,
        test_wrong_password,
        test_empty_message,
        test_verification,
        test_method_switching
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