# app/services/model_service.py
import torch
import torch.nn as nn
import torch.nn.functional as F
from typing import List, Tuple
import random

class ImprovedTextCNN(nn.Module):
    def __init__(self, vocab_size=10000, embedding_dim=128, num_classes=6, 
                 num_filters=64, kernel_sizes=[3,5,7], dropout_rate=0.5):
        super(ImprovedTextCNN, self).__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim, padding_idx=0)
        self.convs = nn.ModuleList([
            nn.Sequential(
                nn.Conv1d(embedding_dim, num_filters, k, padding=k//2),
                nn.BatchNorm1d(num_filters),
                nn.ReLU(inplace=True),
                nn.AdaptiveMaxPool1d(1)
            ) for k in kernel_sizes
        ])
        self.fc = nn.Sequential(
            nn.Dropout(dropout_rate),
            nn.Linear(len(kernel_sizes) * num_filters, 128),
            nn.ReLU(inplace=True),
            nn.Dropout(dropout_rate),
            nn.Linear(128, num_classes)
        )
    
    def forward(self, x):
        x = self.embedding(x)
        x = x.permute(0, 2, 1)
        conv_outputs = []
        for conv in self.convs:
            out = conv(x)
            conv_outputs.append(out.squeeze(-1))
        x = torch.cat(conv_outputs, dim=1)
        return self.fc(x)


class ModelService:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ready = False
        return cls._instance
    
    async def initialize(self, model_path: str, word2idx_path: str, max_len: int = 128):
        print(f"⚠️ 加载假模型: {model_path}")
        # 加载词表
        try:
            self.word2idx = torch.load(word2idx_path, map_location='cpu')
            print(f"✅ 词表加载成功，大小: {len(self.word2idx)}")
        except:
            print("⚠️ 词表加载失败，使用空词表")
            self.word2idx = {'<PAD>': 0, '<UNK>': 1}
        
        # 创建模型
        self.device = torch.device('cpu')
        self.model = ImprovedTextCNN(vocab_size=len(self.word2idx))
        self.model.to(self.device)
        self.model.eval()
        
        self._ready = True
        print("✅ 假模型加载完成")
    
    async def predict(self, text: str) -> Tuple[int, float]:
        """返回随机情感结果（假模型）"""
        # 随机返回0-5的情感标签
        sentiment = random.randint(0, 5)
        confidence = round(random.uniform(0.7, 0.99), 4)
        return sentiment, confidence
    
    async def batch_predict(self, texts: List[str], batch_size: int = 32) -> List[Tuple[int, float]]:
        """批量预测"""
        return [(random.randint(0, 5), round(random.uniform(0.7, 0.99), 4)) for _ in texts]
    
    @property
    def is_ready(self):
        return self._ready


# 全局单例
model_service = ModelService()