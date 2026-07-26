PYTHON ?= python

.PHONY: install test examples check

install:
	$(PYTHON) -m pip install -e .

test:
	$(PYTHON) -m unittest discover -s tests -v

examples:
	$(PYTHON) examples/01_foundations/hello_genesis.py
	$(PYTHON) examples/02_neural_network/xor_autodiff.py --steps 500
	$(PYTHON) examples/03_tokenizer/byte_tokenizer.py "مرحبا Genesis"
	$(PYTHON) examples/04_transformer/self_attention.py
	$(PYTHON) examples/05_dataset/build_corpus.py
	$(PYTHON) examples/06_training/train_bigram.py --length 80

check: test examples
