import unittest

from byte_pair_encoding import BPETokenizer


CORPUS = "the quick brown fox jumps over the lazy dog.".split()


class BPETokenizerTest(unittest.TestCase):
    def setUp(self):
        self.tokenizer = BPETokenizer(vocab_size=50, word_list=CORPUS)

    def test_trains_on_the_word_list_it_is_given(self):
        # Importing the class (rather than running the script) must work, and
        # training must use the word list passed to the constructor.
        tokenizer = BPETokenizer(vocab_size=50, word_list=["ab", "ab"])
        self.assertEqual(tokenizer.charset, {"_", "a", "b"})
        self.assertEqual(tokenizer.merges, [("_", "a"), ("_a", "b")])

    def test_training_words_become_single_tokens(self):
        for word in CORPUS:
            self.assertEqual(self.tokenizer.tokenize_word(word), ["_" + word])

    def test_unseen_characters_become_unk(self):
        self.assertEqual(self.tokenizer.tokenize_word("7"), ["_", "<UNK>"])

    def test_tokenize_sentence_returns_one_list_per_word(self):
        tokens = self.tokenizer.tokenize_sentence("the dog was lazy but still quick")
        self.assertEqual(len(tokens), 7)
        self.assertEqual(tokens[0], ["_the"])


if __name__ == "__main__":
    unittest.main()
