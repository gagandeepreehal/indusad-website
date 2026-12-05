# Third-party annotation notices

INDUS-AD publishes generated annotations under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The release contains no pretrained model weights. The upstream terms below apply to the respective models or code.

## Semantic masks

[Mask2Former Swin Large, trained on Mapillary Vistas](https://huggingface.co/facebook/mask2former-swin-large-mapillary-vistas-semantic/tree/4772b6bf101d91f2534c106dc524d906aeb3c68a) generates semantic masks and class fractions. The [model zoo](https://github.com/facebookresearch/Mask2Former/blob/main/MODEL_ZOO.md#license) lists downloadable weights under CC BY-NC 4.0. The [repository code](https://github.com/facebookresearch/Mask2Former/blob/main/LICENSE) uses MIT.

Attribution: Bowen Cheng, Ishan Misra, Alexander G. Schwing, Alexander Kirillov, and Rohit Girdhar, *Masked-attention Mask Transformer for Universal Image Segmentation*, CVPR 2022.

## Depth maps

[Depth Anything V2 Metric VKITTI Large](https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-VKITTI-Large/tree/070e97e4b80e317ec1d03c19927304f4091a180b) generates monocular depth estimates. The pinned metric checkpoint is listed under Apache 2.0, consistent with the [model author's clarification](https://github.com/LiheYoung/Depth-Anything/issues/191#issuecomment-2169113532).

Attribution: Lihe Yang, Bingyi Kang, Zilong Huang, Zhen Zhao, Xiaogang Xu, Jiashi Feng, and Hengshuang Zhao, *Depth Anything V2*, NeurIPS 2024.

## Weather labels

[CLIP ViT-B/32](https://huggingface.co/openai/clip-vit-base-patch32/tree/3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268) produces image-based weather scores. OpenAI's [CLIP repository](https://github.com/openai/CLIP/blob/main/LICENSE) uses MIT. The pinned Hugging Face model card does not list a license for the converted checkpoint.

Attribution: Alec Radford et al., *Learning Transferable Visual Models From Natural Language Supervision*, ICML 2021.
