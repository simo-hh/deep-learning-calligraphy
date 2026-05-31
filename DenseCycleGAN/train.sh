python train.py \
--dataroot ./datasets/kai2liu \
--name liu_cyclegan_grayscale \
--model cycle_gan \
--netG densenet_5blocks \
--save_epoch_freq 50 \
--preprocess none \
--input_nc 1 \
--output_nc 1 \
--no_flip \
--norm instance \
--num_threads 16 \
--batch_size 16
#--continue_train \
#--epoch_count 1
