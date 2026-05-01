package com.example.a11_graphicbitmap;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Canvas;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.os.Bundle;
import android.view.View;

import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(new MyView(this));
    }

    class MyView extends View {
        public MyView(Context context) {
            super(context);
        }

        @Override
        protected void onDraw(Canvas canvas) {
            super.onDraw(canvas);
            Paint paint = new Paint();

            Matrix m = new Matrix();
            m.preScale(1, -1);

            Bitmap b = BitmapFactory.decodeResource(getResources(), R.drawable.house);
            Bitmap mb = Bitmap.createBitmap(b, 0, 0, b.getWidth(), b.getHeight(), m, false);
            Bitmap sb = Bitmap.createScaledBitmap(b, 600, 600, false);

            canvas.drawBitmap(mb, 0, 0, null);
            canvas.drawBitmap(sb, 100, 100, null);
        }
    }
}