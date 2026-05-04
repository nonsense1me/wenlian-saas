# app/utils/preprocess.py
import torch
import jieba
import nltk
import re
from typing import List, Dict

# 下载nltk数据（首次运行）
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

class TextPreprocessor:
    """文本预处理器 - 简化版，先把项目跑起来"""
    
    def __init__(self, word2idx: Dict[str, int], max_len: int = 128):
        self.word2idx = word2idx
        self.max_len = max_len
        self.unk_idx = word2idx.get('<UNK>', 1)
        self.pad_idx = word2idx.get('<PAD>', 0)
    
    def tokenize(self, text: str) -> List[str]:
        """简单分词"""
        text = text.lower().strip()
        tokens = []
        
        # 中文分词
        chinese_chars = ''.join([c for c in text if '\u4e00' <= c <= '\u9fff'])
        if chinese_chars:
            tokens.extend(jieba.lcut(chinese_chars))
        
        # 英文分词
        english_part = ''.join([c for c in text if c.isalpha() or c == ' '])
        if english_part.strip():
            tokens.extend(nltk.word_tokenize(english_part))
        
        return tokens if tokens else ['<UNK>']
    
    def text_to_sequence(self, text: str) -> torch.Tensor:
        """文本转索引序列"""
        tokens = self.tokenize(text)
        
        # 截断或填充
        if len(tokens) > self.max_len:
            tokens = tokens[:self.max_len]
        else:
            tokens = tokens + ['<PAD>'] * (self.max_len - len(tokens))
        
        # 转换为索引
        seq = [self.word2idx.get(token, self.unk_idx) for token in tokens]
        return torch.tensor(seq, dtype=torch.long)
    
    def batch_text_to_sequences(self, texts: List[str]) -> torch.Tensor:
        """批量转换"""
        sequences = [self.text_to_sequence(text) for text in texts]
        return torch.stack(sequences)