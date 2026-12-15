package com.github.tvbox.osc.ui.adapter;

import android.graphics.Color;
import android.widget.TextView;

import com.chad.library.adapter.base.BaseQuickAdapter;
import com.chad.library.adapter.base.BaseViewHolder;
import com.github.tvbox.osc.R;
import com.github.tvbox.osc.bean.LiveEpgDate;

import java.util.ArrayList;

public class LiveEpgDateAdapter extends BaseQuickAdapter<LiveEpgDate, BaseViewHolder> {

    private int selectedIndex = -1;
    private int focusedIndex = -1;

    public LiveEpgDateAdapter() {
        super(R.layout.item_live_channel_group, new ArrayList<>());
    }

    @Override
    protected void convert(BaseViewHolder holder, LiveEpgDate item) {
        TextView tvGroupName = holder.getView(R.id.tvChannelGroupName);
        tvGroupName.setText(item.getDatePresented());
        if (item.getIndex() == focusedIndex) {
            // 焦点所在日期：高亮
            tvGroupName.setBackgroundColor(mContext.getResources().getColor(R.color.color_1890FF));
            tvGroupName.setTextColor(mContext.getResources().getColor(R.color.color_FFFFFF));
        } else if (item.getIndex() == selectedIndex) {
            // 已选中日期：蓝色文字
            tvGroupName.setBackgroundColor(Color.TRANSPARENT);
            tvGroupName.setTextColor(mContext.getResources().getColor(R.color.color_1890FF));
        } else {
            tvGroupName.setBackgroundColor(Color.TRANSPARENT);
            tvGroupName.setTextColor(mContext.getResources().getColor(R.color.color_CCFFFFFF));
        }
    }

    public void setSelectedIndex(int selectedIndex) {
        if (selectedIndex == this.selectedIndex) return;
        int preSelectedIndex = this.selectedIndex;
        this.selectedIndex = selectedIndex;
        if (preSelectedIndex != -1)
            notifyItemChanged(preSelectedIndex);
        if (this.selectedIndex != -1)
            notifyItemChanged(this.selectedIndex);
    }

    public int getSelectedIndex() {
        return selectedIndex;
    }

    public void setFocusedIndex(int focusedIndex) {
        if (focusedIndex == this.focusedIndex) return;
        int preFocusedIndex = this.focusedIndex;
        this.focusedIndex = focusedIndex;
        if (preFocusedIndex != -1)
            notifyItemChanged(preFocusedIndex);
        if (this.focusedIndex != -1)
            notifyItemChanged(this.focusedIndex);
    }

    public int getFocusedIndex() {
        return focusedIndex;
    }
}
