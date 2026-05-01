package com.example.a04_myarc;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.graphics.RectF;
import android.view.View;

class MyView extends View {
    private Paint mPaints, mFramePaint;
    private RectF mBigOval;
    private float mStart, mSweep;

    private static final float SWEEP_INC = 2;
    private static final float START_INC = 15;

    public MyView(Context context) {
        super(context);

        // FILL 스타일, 빨간색 페인트 설정
        mPaints = new Paint();
        mPaints.setAntiAlias(true);
        mPaints.setStyle(Paint.Style.FILL);
        mPaints.setColor(0x88FF0000); // 반투명 빨간색

        // STROKE 스타일, 녹색, 선폭 3픽셀 페인트 설정
        mFramePaint = new Paint();
        mFramePaint.setAntiAlias(true);
        mFramePaint.setStyle(Paint.Style.STROKE);
        mFramePaint.setStrokeWidth(3);
        mFramePaint.setColor(0x8800FF00); // 반투명 녹색

        mBigOval = new RectF(40, 10, 900, 1000);
    }

    @Override
    protected void onDraw(Canvas canvas) {
        canvas.drawColor(Color.YELLOW); // 배경색 노랑

        // 사각형 그리기
        canvas.drawRect(mBigOval, mFramePaint);

        // 부채꼴 그리기 (점점 커지는 애니메이션 효과)
        canvas.drawArc(mBigOval, mStart, mSweep, false, mPaints);

        mSweep += SWEEP_INC;
        if (mSweep > 360) {
            mSweep -= 360;
            mStart += START_INC;
            if (mStart >= 360) {
                mStart -= 360;
            }
        }

        invalidate(); // 다시 onDraw()가 호출되게 하여 애니메이션 효과 발생
    }
}
