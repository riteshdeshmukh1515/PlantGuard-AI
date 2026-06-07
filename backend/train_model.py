"""
PlantGuard AI - Model Training Script
Train a CNN model on the PlantVillage dataset for plant disease detection.

Compatible with Python 3.13.x

Usage:
    python train_model.py --dataset_path /path/to/PlantVillage --epochs 25 --batch_size 32

The dataset should be organized as:
    dataset_path/
    ├── Tomato___Bacterial_spot/
    │   ├── image1.jpg
    │   ├── image2.jpg
    │   └── ...
    ├── Tomato___Early_blight/
    │   ├── image1.jpg
    │   └── ...
    ├── Tomato___healthy/
    │   └── ...
    └── ...
"""

import argparse
import os
import json
import sys
from pathlib import Path


def check_tensorflow():
    """Check if TensorFlow is installed and compatible"""
    try:
        import tensorflow as tf
        print(f"✅ TensorFlow version: {tf.__version__}")
        gpus = tf.config.list_physical_devices('GPU')
        print(f"🎮 GPU devices: {len(gpus)}")
        if gpus:
            for gpu in gpus:
                print(f"   - {gpu.name}")
        return True
    except ImportError:
        print("❌ TensorFlow not installed!")
        print("\nTo install TensorFlow for Python 3.13:")
        print("  pip install tensorflow>=2.16.0")
        print("\nNote: If you encounter issues, try:")
        print("  pip install tf-nightly")
        return False


def main():
    parser = argparse.ArgumentParser(description='Train Plant Disease Detection Model')
    parser.add_argument('--dataset_path', type=str, required=True,
                        help='Path to the PlantVillage dataset directory')
    parser.add_argument('--output_dir', type=str, default='model',
                        help='Directory to save the trained model')
    parser.add_argument('--epochs', type=int, default=25,
                        help='Number of training epochs (default: 25)')
    parser.add_argument('--batch_size', type=int, default=32,
                        help='Batch size for training (default: 32)')
    parser.add_argument('--image_size', type=int, default=224,
                        help='Input image size (default: 224)')
    parser.add_argument('--learning_rate', type=float, default=0.001,
                        help='Learning rate (default: 0.001)')
    parser.add_argument('--validation_split', type=float, default=0.2,
                        help='Validation split ratio (default: 0.2)')
    
    args = parser.parse_args()
    
    # Check TensorFlow
    if not check_tensorflow():
        sys.exit(1)
    
    import tensorflow as tf
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import (
        Conv2D, MaxPooling2D, Dense, Flatten, Dropout,
        BatchNormalization, GlobalAveragePooling2D
    )
    from tensorflow.keras.optimizers import Adam
    from tensorflow.keras.callbacks import (
        EarlyStopping, ReduceLROnPlateau, ModelCheckpoint
    )
    import numpy as np
    
    # ============ Configuration ============
    IMAGE_SIZE = (args.image_size, args.image_size)
    BATCH_SIZE = args.batch_size
    EPOCHS = args.epochs
    LEARNING_RATE = args.learning_rate
    VALIDATION_SPLIT = args.validation_split
    
    # ============ Data Loading ============
    print(f"\n📂 Loading dataset from: {args.dataset_path}")
    
    if not os.path.exists(args.dataset_path):
        print(f"❌ Dataset not found at: {args.dataset_path}")
        print("\n📥 Download the PlantVillage dataset from:")
        print("   https://www.kaggle.com/datasets/emmarex/plantdisease")
        print("\n📁 Then extract and provide the path to the extracted folder.")
        return
    
    # Count classes and images
    classes = sorted([
        d for d in os.listdir(args.dataset_path) 
        if os.path.isdir(os.path.join(args.dataset_path, d))
    ])
    num_classes = len(classes)
    
    if num_classes == 0:
        print("❌ No class folders found in dataset directory!")
        print("   The dataset should contain folders for each disease class.")
        return
    
    total_images = 0
    print("\n📊 Dataset Overview:")
    print("-" * 50)
    for cls in classes:
        cls_path = os.path.join(args.dataset_path, cls)
        num_images = len([
            f for f in os.listdir(cls_path) 
            if f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif'))
        ])
        total_images += num_images
        print(f"  📁 {cls}: {num_images} images")
    
    print("-" * 50)
    print(f"  📈 Total classes: {num_classes}")
    print(f"  📸 Total images: {total_images}")
    
    # ============ Data Preprocessing ============
    print("\n🔄 Setting up data generators with augmentation...")
    
    train_datagen = ImageDataGenerator(
        rescale=1.0/255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        vertical_flip=False,
        fill_mode='nearest',
        validation_split=VALIDATION_SPLIT
    )
    
    val_datagen = ImageDataGenerator(
        rescale=1.0/255,
        validation_split=VALIDATION_SPLIT
    )
    
    print("\n📥 Loading training data...")
    train_generator = train_datagen.flow_from_directory(
        args.dataset_path,
        target_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training',
        shuffle=True,
        seed=42
    )
    
    print("📥 Loading validation data...")
    val_generator = val_datagen.flow_from_directory(
        args.dataset_path,
        target_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation',
        shuffle=False,
        seed=42
    )
    
    # Get class names
    class_names = list(train_generator.class_indices.keys())
    print(f"\n📋 Number of classes: {len(class_names)}")
    
    # ============ Model Architecture ============
    print("\n🏗️ Building CNN model architecture...")
    
    model = Sequential([
        # Block 1
        Conv2D(32, (3, 3), activation='relu', padding='same', 
               input_shape=(*IMAGE_SIZE, 3)),
        BatchNormalization(),
        Conv2D(32, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        Dropout(0.25),
        
        # Block 2
        Conv2D(64, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        Conv2D(64, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        Dropout(0.25),
        
        # Block 3
        Conv2D(128, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        Conv2D(128, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        Dropout(0.25),
        
        # Block 4
        Conv2D(256, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        Conv2D(256, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        Dropout(0.25),
        
        # Classification Head
        GlobalAveragePooling2D(),
        Dense(512, activation='relu'),
        BatchNormalization(),
        Dropout(0.5),
        Dense(256, activation='relu'),
        BatchNormalization(),
        Dropout(0.5),
        Dense(num_classes, activation='softmax')
    ])
    
    print("\n📐 Model Summary:")
    model.summary()
    
    # ============ Compile Model ============
    optimizer = Adam(learning_rate=LEARNING_RATE)
    
    model.compile(
        optimizer=optimizer,
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # ============ Callbacks ============
    os.makedirs(args.output_dir, exist_ok=True)
    
    callbacks = [
        EarlyStopping(
            monitor='val_accuracy',
            patience=10,
            restore_best_weights=True,
            verbose=1
        ),
        ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.2,
            patience=5,
            min_lr=1e-7,
            verbose=1
        ),
        ModelCheckpoint(
            filepath=os.path.join(args.output_dir, 'best_model.keras'),
            monitor='val_accuracy',
            save_best_only=True,
            verbose=1
        )
    ]
    
    # ============ Training ============
    print(f"\n🚀 Starting training...")
    print(f"   Epochs: {EPOCHS}")
    print(f"   Batch Size: {BATCH_SIZE}")
    print(f"   Image Size: {IMAGE_SIZE}")
    print(f"   Learning Rate: {LEARNING_RATE}")
    print(f"   Training samples: {train_generator.samples}")
    print(f"   Validation samples: {val_generator.samples}")
    print("-" * 50)
    
    history = model.fit(
        train_generator,
        epochs=EPOCHS,
        validation_data=val_generator,
        callbacks=callbacks,
        verbose=1
    )
    
    # ============ Save Model ============
    print("\n💾 Saving model...")
    
    # Save in Keras format (recommended for TF 2.16+)
    model_path_keras = os.path.join(args.output_dir, 'plant_disease_model.keras')
    model.save(model_path_keras)
    print(f"  ✅ Keras model saved: {model_path_keras}")
    
    # Also save in H5 format for compatibility
    model_path_h5 = os.path.join(args.output_dir, 'plant_disease_model.h5')
    try:
        model.save(model_path_h5)
        print(f"  ✅ H5 model saved: {model_path_h5}")
    except Exception as e:
        print(f"  ⚠️ Could not save H5 format: {e}")
    
    # Save class names
    class_names_path = os.path.join(args.output_dir, 'class_names.json')
    with open(class_names_path, 'w') as f:
        json.dump(class_names, f, indent=2)
    print(f"  ✅ Class names saved: {class_names_path}")
    
    # Save training history
    history_path = os.path.join(args.output_dir, 'training_history.json')
    history_dict = {
        'accuracy': [float(x) for x in history.history['accuracy']],
        'val_accuracy': [float(x) for x in history.history['val_accuracy']],
        'loss': [float(x) for x in history.history['loss']],
        'val_loss': [float(x) for x in history.history['val_loss']]
    }
    with open(history_path, 'w') as f:
        json.dump(history_dict, f, indent=2)
    print(f"  ✅ Training history saved: {history_path}")
    
    # Save model info
    model_info = {
        'num_classes': num_classes,
        'class_names': class_names,
        'image_size': list(IMAGE_SIZE),
        'epochs_trained': len(history.history['accuracy']),
        'best_val_accuracy': float(max(history.history['val_accuracy'])),
        'best_val_loss': float(min(history.history['val_loss'])),
        'total_parameters': model.count_params(),
        'tensorflow_version': tf.__version__
    }
    
    info_path = os.path.join(args.output_dir, 'model_info.json')
    with open(info_path, 'w') as f:
        json.dump(model_info, f, indent=2)
    print(f"  ✅ Model info saved: {info_path}")
    
    # ============ Results ============
    print("\n" + "="*50)
    print("🎉 Training Complete!")
    print("="*50)
    print(f"  📊 Best Validation Accuracy: {model_info['best_val_accuracy']*100:.2f}%")
    print(f"  📉 Best Validation Loss: {model_info['best_val_loss']:.4f}")
    print(f"  🔢 Total Parameters: {model_info['total_parameters']:,}")
    print(f"  🔄 Epochs Trained: {model_info['epochs_trained']}")
    print(f"\n  📁 Model saved to: {os.path.abspath(args.output_dir)}")
    print("\n" + "="*50)
    print("🚀 To use the trained model, run:")
    print(f"   export MODEL_PATH={args.output_dir}/plant_disease_model.keras")
    print("   python main.py")
    print("="*50)


if __name__ == "__main__":
    main()
