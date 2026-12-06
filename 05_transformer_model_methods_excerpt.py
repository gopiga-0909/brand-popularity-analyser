"""
Extracted from project PDF, printed pages 29–31.
These are methods shown without their containing class and required imports.
They depend on attributes/functions (self.layers, self.tok_embed, torch, F, etc.)
that are not included in the visible source-code excerpt.
"""
def work(self, inp, seg=None, layers=None):
    if layers is not None:
        tot_layers = len(self.layers)
        for x in layers:
            if not (-tot_layers <= x < tot_layers):
                raise ValueError('layer %d out of range ' % x)
        layers = [(x + tot_layers if x < 0 else x) for x in layers]
        max_layer_id = max(layers)

    seq_len, bsz = inp.size()
    if seg is None:
        seg = torch.zeros_like(inp)
    x = self.tok_embed(inp) + self.seg_embed(seg) + self.pos_embed(inp)
    x = self.emb_layer_norm(x)
    x = F.dropout(x, p=self.dropout, training=self.training)
    padding_mask = torch.eq(inp, self.vocab.padding_idx)
    if not padding_mask.any():
        padding_mask = None
    xs = []
    for layer_id, layer in enumerate(self.layers):
        x, _, _ = layer(x, self_padding_mask=padding_mask)
        xs.append(x)
        if layers is not None and layer_id >= max_layer_id:
            break
    if layers is not None:
        x = torch.stack([xs[i] for i in layers])
        z = torch.tanh(self.one_more_nxt_snt(x[:, 0, :, :]))
    else:
        z = torch.tanh(self.one_more_nxt_snt(x[0]))
    return x, z


def forward(self, truth, inp, seg, msk, nxt_snt_flag):
    seq_len, bsz = inp.size()
    x = self.tok_embed(inp) + self.seg_embed(seg) + self.pos_embed(inp)
    x = self.emb_layer_norm(x)
    x = F.dropout(x, p=self.dropout, training=self.training)
    padding_mask = torch.eq(truth, self.vocab.padding_idx)
    if not padding_mask.any():
        padding_mask = None
    for layer in self.layers:
        x, _, _ = layer(x, self_padding_mask=padding_mask)
    masked_x = x.masked_select(msk.unsqueeze(-1))
    masked_x = masked_x.view(-1, self.embed_dim)
    gold = truth.masked_select(msk)
    y = self.one_more_layer_norm(gelu(self.one_more(masked_x)))
    out_proj_weight = self.tok_embed.weight
    if self.approx is None:
        log_probs = torch.log_softmax(
            F.linear(y, out_proj_weight, self.out_proj_bias), -1
        )
    else:
        log_probs = self.approx.log_prob(y)
    loss = F.nll_loss(log_probs, gold, reduction='mean')
    z = torch.tanh(self.one_more_nxt_snt(x[0]))
    nxt_snt_pred = torch.sigmoid(self.nxt_snt_pred(z).squeeze(1))
    nxt_snt_acc = torch.eq(
        torch.gt(nxt_snt_pred, 0.5), nxt_snt_flag
    ).float().sum().item()
    nxt_snt_loss = F.binary_cross_entropy(
        nxt_snt_pred, nxt_snt_flag.float(), reduction='mean'
    )
    tot_loss = loss + nxt_snt_loss
    _, pred = log_probs.max(-1)
    tot_tokens = msk.float().sum().item()
    acc = torch.eq(pred, gold).float().sum().item()
    return (pred, gold), tot_loss, acc, tot_tokens, nxt_snt_acc, bsz
