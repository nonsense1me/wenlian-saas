# create_fake_model_files.py
# 运行这个脚本，它会创建两个假的模型文件
# 这样你的Web项目就能先跑起来了

import torch
import torch.nn as nn
import os

# 创建 models 目录
os.makedirs('models', exist_ok=True)

# ========== 1. 创建一个假的词表 ==========
# 词表就是一个字典：单词 → 数字编号
fake_word2idx = {
    '<PAD>': 0,      # 填充符
    '<UNK>': 1,      # 未知词
    'good': 2,
    'bad': 3,
    '产品': 4,
    '物流': 5,
    '很好': 6,
    '差': 7,
    'amazing': 8,
    'terrible': 9,
    'love': 10,
    'hate': 11,
}
print(f"创建假词表，共 {len(fake_word2idx)} 个词")

# 保存假词表
torch.save(fake_word2idx, 'models/word2idx.pt')
print("✅ 已创建 models/word2idx.pt")

# ========== 2. 创建一个假的模型权重 ==========
# 定义一个和论文结构一致的模型（但参数是随机初始化的）

class FakeTextCNN(nn.Module):
    """假的TextCNN模型，结构和你的论文一致"""
    def __init__(self, vocab_size, embedding_dim=128, num_classes=6, 
                 num_filters=64, kernel_sizes=[3,5,7], dropout_rate=0.5):
        super(FakeTextCNN, self).__init__()
        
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

# 创建模型实例
fake_model = FakeTextCNN(vocab_size=len(fake_word2idx))

# 用随机数初始化权重（假装是训练好的）
def random_init(m):
    if isinstance(m, nn.Linear) or isinstance(m, nn.Conv1d):
        nn.init.xavier_uniform_(m.weight)
        if m.bias is not None:
            nn.init.constant_(m.bias, 0)

fake_model.apply(random_init)

# 保存假的模型权重
torch.save(fake_model.state_dict(), 'models/model_best.pt')
print("✅ 已创建 models/model_best.pt")

print("\n🎉 假文件创建完成！现在你的Web项目可以运行了。")
print("   注意：这个模型是随机初始化的，预测结果不准确")
print("   等以后有了真实训练好的模型，直接覆盖这两个文件即可")