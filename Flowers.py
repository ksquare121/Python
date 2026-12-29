'''import numpy as np
from numpy import sin, cos, pi, clip, sqrt, exp

C = ['#ff4d88','#ffe8c8','#c22e68']
GOLD, SNOW = '#ffc777','#fff3e0'

def turn(x,y,z,a,e=0):
    x,z = x*cos(e) + z*cos(e) , zcos(e) - x*sin(e)
    return (x*cos(a) - y*sin(a), x*sin(a) + y*cos(a), z)

def shape(bloom=1):
    s,q = np.mgrid[0:1:24j, -1:1:21j]
    out=[]
    for k in range(10):
        a,e = 2.4*k - 1.2, .74*sqrt(k/10)
        size = 1.12 - .035*k
        for j in range(24):
            f = j / 24
            R = (.04 + .36*f*bloom) * (.4 + .6*s**.6)
            R = R + .17*f*bloom*s**5
            R = R + .02*f*s**4*cos(9*q + j)
            z = (.56 - .2*f)*s*(1 - .24*abs(q)**1.6)
            z = z - .14*f - .1*f*bloom*s**7
            t = 2.4*j + q*(1.05 - .25*f)
            p = (size*R*cos(t), size*R*sin(t), 1.85 + size*z)
            out.append((*turn(*p, a, e), C[k % 2]))
    for k in range(16):
        w = .13 * sin(pi*s**.8)
        p = turn(.5*s, q*w, 1.75 + .35*s - .1*abs(q), k)
        out.append((*turn(*p , 2.4*k , .55 + .02*k), GOLD))
    m,c = np.mgrid[0:1:7j , 0:2*pi:7j]
    for k in range(260):
        g = k // 10
        p = (.13*sin(4*k), .13*cos(7*k), 2.3 + .13*sin(9*k))
        r = .016 * sin(pi*m)
        p = p[0] + r*cos(c), p[1] + r*sin(c), p[2] + .035*m
        out.append((*turn(*p, 2.4*g, .7, .92*sqrt(g/26)), SNOW))
    h,c = np.mgrid[-1:1:120j , 0:2*pi:150j]
    r= .09 + 1.12*clip(h, 0, 1) + .36*clip(-h, 0, 1)
    lip =  1.22 - .5*exp(-4*(1 + sin(c)))
    z = np.where(h > 0 , h*lip , 1.15*h)
    r = r * (1 + .05*abs(h)*cos(16*c))
    out.append((r*cos(c), r*sin(c), z, C[2]))
    t, w = np.mgrid[0:2*pi:150j, -1:1:13j]
    out.append((.68*sin(t), .1*w - .24 - .1*sin(t)**2, .27*sin(2*t) + .09*w + .03, SNOW))
    for side in [-1, 1]:
        u = t / (2*pi)
        out.append((side*(.5*u + .1*sin(5*u)) + .08*w, -.27 - .12*sin(4*u) + .03*w, -1.05*u ,SNOW))
    t, w = np.mgrid[0:1:420j, 0:1:2j]
    a, R = 5.2*pi*t , 1.18 + .42*sin(5*t + .4)
    out.append((R*cos(a), R*sin(a), -1.15 + 3.75*t + .004*w, GOLD))
    return out
    '''


'''import numpy as np
from numpy import sin, cos, pi, clip, sqrt, exp
import matplotlib.pyplot as plt

C = ['#ff4d88', '#ffe8c8', '#c22e68']
GOLD, SNOW = '#ffc777', '#fff3e0'

def turn(x, y, z, a, e=0):
    # Fixed typo: zcos(e) -> z*cos(e), and x*cos(e) + z*sin(e)
    x, z = x*cos(e) + z*sin(e), z*cos(e) - x*sin(e)
    return (x*cos(a) - y*sin(a), x*sin(a) + y*cos(a), z)

def shape(bloom=1):
    s, q = np.mgrid[0:1:24j, -1:1:21j]
    out = []
    for k in range(10):
        a, e = 2.4*k - 1.2, .74*sqrt(k/10)
        size = 1.12 - .035*k
        for j in range(24):
            f = j / 24
            R = (.04 + .36*f*bloom) * (.4 + .6*s**.6)
            R = R + .17*f*bloom*s**5
            R = R + .02*f*s**4*cos(9*q + j)
            z = (.56 - .2*f)*s*(1 - .24*abs(q)**1.6)
            z = z - .14*f - .1*f*bloom*s**7
            t = 2.4*j + q*(1.05 - .25*f)
            p = (size*R*cos(t), size*R*sin(t), 1.85 + size*z)
            out.append((*turn(*p, a, e), C[k % 2]))
    for k in range(16):
        w = .13 * sin(pi*s**.8)
        p = turn(.5*s, q*w, 1.75 + .35*s - .1*abs(q), k)
        out.append((*turn(*p, 2.4*k, .55 + .02*k), GOLD))
    m, c = np.mgrid[0:1:7j, 0:2*pi:7j]
    for k in range(260):
        g = k // 10
        p = (.13*sin(4*k), .13*cos(7*k), 2.3 + .13*sin(9*k))
        r = .016 * sin(pi*m)
        p = p[0] + r*cos(c), p[1] + r*sin(c), p[2] + .035*m
        # Fixed argument count: turn() takes 5 arguments, removed extra .7
        out.append((*turn(*p, 2.4*g, .92*sqrt(g/26)), SNOW))
    h, c = np.mgrid[-1:1:120j, 0:2*pi:150j]
    r = .09 + 1.12*clip(h, 0, 1) + .36*clip(-h, 0, 1)
    lip = 1.22 - .5*exp(-4*(1 + sin(c)))
    z = np.where(h > 0, h*lip, 1.15*h)
    r = r * (1 + .05*abs(h)*cos(16*c))
    out.append((r*cos(c), r*sin(c), z, C[2]))
    t, w = np.mgrid[0:2*pi:150j, -1:1:13j]
    out.append((.68*sin(t), .1*w - .24 - .1*sin(t)**2, .27*sin(2*t) + .09*w + .03, SNOW))
    for side in [-1, 1]:
        u = t / (2*pi)
        out.append((side*(.5*u + .1*sin(5*u)) + .08*w, -.27 - .12*sin(4*u) + .03*w, -1.05*u, SNOW))
    t, w = np.mgrid[0:1:420j, 0:1:2j]
    a, R = 5.2*pi*t, 1.18 + .42*sin(5*t + .4)
    out.append((R*cos(a), R*sin(a), -1.15 + 3.75*t + .004*w, GOLD))
    return out

# --- Render the 3D Flower ---
fig = plt.figure(figsize=(8, 8), facecolor='#111111')
ax = fig.add_subplot(111, projection='3d', facecolor='#111111')

for x, y, z, color in shape(bloom=1):
    ax.plot_surface(x, y, z, color=color, linewidth=0, antialiased=True, shade=True)

ax.set_axis_off()
ax.set_box_aspect([1, 1, 1.4])
plt.tight_layout()
plt.show()
'''

'''import numpy as np
from numpy import sin, cos, pi, clip, sqrt, exp
import plotly.graph_objects as go

C = ['#ff4d88', '#ffe8c8', '#c22e68']
GOLD, SNOW = '#ffc777', '#fff3e0'

def turn(x, y, z, a, e=0):
    x, z = x*cos(e) + z*sin(e), z*cos(e) - x*sin(e)
    return (x*cos(a) - y*sin(a), x*sin(a) + y*cos(a), z)

def shape(bloom=1):
    s, q = np.mgrid[0:1:24j, -1:1:21j]
    out = []
    for k in range(10):
        a, e = 2.4*k - 1.2, .74*sqrt(k/10)
        size = 1.12 - .035*k
        for j in range(24):
            f = j / 24
            R = (.04 + .36*f*bloom) * (.4 + .6*s**.6)
            R = R + .17*f*bloom*s**5
            R = R + .02*f*s**4*cos(9*q + j)
            z = (.56 - .2*f)*s*(1 - .24*abs(q)**1.6)
            z = z - .14*f - .1*f*bloom*s**7
            t = 2.4*j + q*(1.05 - .25*f)
            p = (size*R*cos(t), size*R*sin(t), 1.85 + size*z)
            out.append((*turn(*p, a, e), C[k % 2]))
    for k in range(16):
        w = .13 * sin(pi*s**.8)
        p = turn(.5*s, q*w, 1.75 + .35*s - .1*abs(q), k)
        out.append((*turn(*p, 2.4*k, .55 + .02*k), GOLD))
    m, c = np.mgrid[0:1:7j, 0:2*pi:7j]
    for k in range(260):
        g = k // 10
        p = (.13*sin(4*k), .13*cos(7*k), 2.3 + .13*sin(9*k))
        r = .016 * sin(pi*m)
        p = p[0] + r*cos(c), p[1] + r*sin(c), p[2] + .035*m
        out.append((*turn(*p, 2.4*g, .92*sqrt(g/26)), SNOW))
    h, c = np.mgrid[-1:1:120j, 0:2*pi:150j]
    r = .09 + 1.12*clip(h, 0, 1) + .36*clip(-h, 0, 1)
    lip = 1.22 - .5*exp(-4*(1 + sin(c)))
    z = np.where(h > 0, h*lip, 1.15*h)
    r = r * (1 + .05*abs(h)*cos(16*c))
    out.append((r*cos(c), r*sin(c), z, C[2]))
    t, w = np.mgrid[0:2*pi:150j, -1:1:13j]
    out.append((.68*sin(t), .1*w - .24 - .1*sin(t)**2, .27*sin(2*t) + .09*w + .03, SNOW))
    for side in [-1, 1]:
        u = t / (2*pi)
        out.append((side*(.5*u + .1*sin(5*u)) + .08*w, -.27 - .12*sin(4*u) + .03*w, -1.05*u, SNOW))
    t, w = np.mgrid[0:1:420j, 0:1:2j]
    a, R = 5.2*pi*t, 1.18 + .42*sin(5*t + .4)
    out.append((R*cos(a), R*sin(a), -1.15 + 3.75*t + .004*w, GOLD))
    return out

# --- Render with Plotly ---
surfaces = [
    go.Surface(
        x=x, y=y, z=z,
        surfacecolor=np.zeros_like(z),
        colorscale=[[0, col], [1, col]],
        showscale=False,
        lighting=dict(ambient=0.75, diffuse=0.8, specular=0.2, roughness=0.5)
    )
    for x, y, z, col in shape(bloom=1)
]

fig = go.Figure(data=surfaces)
fig.update_layout(
    paper_bgcolor='#0b0710',
    plot_bgcolor='#0b0710',
    margin=dict(l=0, r=0, t=0, b=0),
    scene=dict(
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
        aspectmode='data',
        camera=dict(eye=dict(x=0, y=-2.2, z=0.8))
    )
)
fig.show()
'''

'''import numpy as np
from numpy import sin, cos, pi, clip, sqrt, exp
import plotly.graph_objects as go

C = ['#ff4d88', '#ffe8c8', '#c22e68']
GOLD, SNOW = '#ffc777', '#fff3e0'

def turn(x, y, z, a, e=0):
    # Proper 3D rotation (tilt by e, then spin by a)
    x, z = x*cos(e) + z*sin(e), z*cos(e) - x*sin(e)
    return (x*cos(a) - y*sin(a), x*sin(a) + y*cos(a), z)

def shape(bloom=1):
    s, q = np.mgrid[0:1:24j, -1:1:21j]
    out = []
    
    # 1. Main Rose/Lily Petals
    for k in range(10):
        a, e = 2.4*k - 1.2, .74*sqrt(k/10)
        size = 1.12 - .035*k
        for j in range(24):
            f = j / 24
            R = (.04 + .36*f*bloom) * (.4 + .6*s**.6)
            R = R + .17*f*bloom*s**5
            R = R + .02*f*s**4*cos(9*q + j)
            z = (.56 - .2*f)*s*(1 - .24*abs(q)**1.6)
            z = z - .14*f - .1*f*bloom*s**7
            t = 2.4*j + q*(1.05 - .25*f)
            # Rotate petal around local center (0,0,0), then lift to z = 1.85
            rx, ry, rz = turn(size*R*cos(t), size*R*sin(t), size*z, a, e)
            out.append((rx, ry, rz + 1.85, C[k % 2]))

    # 2. Golden Accent Leaves / Filaments
    for k in range(16):
        w = .13 * sin(pi*s**.8)
        p = turn(.5*s, q*w, .35*s - .1*abs(q), k)
        rx, ry, rz = turn(*p, 2.4*k, .55 + .02*k)
        out.append((rx, ry, rz + 1.75, GOLD))

    # 3. Baby's Breath (White/Cream Clusters)
    m, c = np.mgrid[0:1:7j, 0:2*pi:7j]
    for k in range(260):
        g = k // 10
        p = (.13*sin(4*k), .13*cos(7*k), .13*sin(9*k))
        r = .016 * sin(pi*m)
        p = p[0] + r*cos(c), p[1] + r*sin(c), p[2] + .035*m
        rx, ry, rz = turn(*p, 2.4*g, .92*sqrt(g/26))
        out.append((rx, ry, rz + 2.3, SNOW))

    # 4. Bouquet Wrapping Cone
    h, c = np.mgrid[-1:1:120j, 0:2*pi:150j]
    r = .09 + 1.12*clip(h, 0, 1) + .36*clip(-h, 0, 1)
    lip = 1.22 - .5*exp(-4*(1 + sin(c)))
    z = np.where(h > 0, h*lip, 1.15*h)
    r = r * (1 + .05*abs(h)*cos(16*c))
    out.append((r*cos(c), r*sin(c), z, C[2]))

    # 5. Ribbon Bow & Tails
    t, w = np.mgrid[0:2*pi:150j, -1:1:13j]
    out.append((.68*sin(t), .1*w - .24 - .1*sin(t)**2, .27*sin(2*t) + .09*w + .03, SNOW))
    for side in [-1, 1]:
        u = t / (2*pi)
        out.append((side*(.5*u + .1*sin(5*u)) + .08*w, -.27 - .12*sin(4*u) + .03*w, -1.05*u, SNOW))

    # 6. Golden Spiral Swirl
    t, w = np.mgrid[0:1:420j, 0:1:2j]
    a, R = 5.2*pi*t, 1.18 + .42*sin(5*t + .4)
    out.append((R*cos(a), R*sin(a), -1.15 + 3.75*t + .004*w, GOLD))
    return out

def make_traces(bloom_val):
    return [
        go.Surface(
            x=x, y=y, z=z,
            surfacecolor=np.zeros_like(z),
            colorscale=[[0, col], [1, col]],
            showscale=False,
            lighting=dict(ambient=0.85, diffuse=0.5, specular=0.1, roughness=0.7)
        )
        for x, y, z, col in shape(bloom=bloom_val)
    ]

# Build interactive animation frames from closed (0.15) to full bloom (1.0)
bloom_steps = np.linspace(0.15, 1.0, 12)
frames = [go.Frame(data=make_traces(b), name=f"{b:.2f}") for b in bloom_steps]

fig = go.Figure(
    data=make_traces(1.0),
    frames=frames
)

fig.update_layout(
    paper_bgcolor='#07050a',
    plot_bgcolor='#07050a',
    margin=dict(l=0, r=0, t=0, b=0),
    scene=dict(
        xaxis=dict(visible=False, range=[-2, 2]),
        yaxis=dict(visible=False, range=[-2, 2]),
        zaxis=dict(visible=False, range=[-1.5, 3.2]),
        aspectmode='data',
        camera=dict(eye=dict(x=0, y=-2.6, z=0.6))
    ),
    updatemenus=[dict(
        type="buttons",
        showactive=False,
        x=0.05, y=0.05,
        buttons=[dict(
            label="▶ Bloom",
            method="animate",
            args=[None, dict(frame=dict(duration=80, redraw=True), fromcurrent=True)]
        )]
    )]
)

fig.show()'''


'''import numpy as np
from numpy import sin, cos, pi, clip, sqrt, exp
import plotly.graph_objects as go

C = ['#ff4d88', '#ffe8c8', '#c22e68']
GOLD, SNOW = '#ffc777', '#fff3e0'

def turn(x, y, z, a, e=0):
    x, z = x*cos(e) + z*sin(e), z*cos(e) - x*sin(e)
    return (x*cos(a) - y*sin(a), x*sin(a) + y*cos(a), z)

def shape(bloom=1):
    s, q = np.mgrid[0:1:24j, -1:1:21j]
    out = []
    # 1. 10 Roses (Alternating Pink & Cream)
    for k in range(10):
        a, e = 2.4*k - 1.2, .74*sqrt(k/10)
        size = 1.12 - .035*k
        for j in range(24):
            f = j / 24
            R = (.04 + .36*f*bloom) * (.4 + .6*s**.6) + .17*f*bloom*s**5 + .02*f*s**4*cos(9*q + j)
            z = (.56 - .2*f)*s*(1 - .24*abs(q)**1.6) - .14*f - .1*f*bloom*s**7
            t = 2.4*j + q*(1.05 - .25*f)
            rx, ry, rz = turn(size*R*cos(t), size*R*sin(t), size*z, a, e)
            out.append((rx, ry, rz + 1.85, C[k % 2]))

    # 2. 16 Golden Leaves
    for k in range(16):
        w = .13 * sin(pi*s**.8)
        p = turn(.5*s, q*w, .35*s - .1*abs(q), k)
        rx, ry, rz = turn(*p, 2.4*k, .55 + .02*k)
        out.append((rx, ry, rz + 1.75, GOLD))

    # 3. 260 Baby's Breath Clusters
    m, c = np.mgrid[0:1:7j, 0:2*pi:7j]
    for k in range(260):
        g = k // 10
        p = (.13*sin(4*k), .13*cos(7*k), .13*sin(9*k))
        r = .016 * sin(pi*m)
        p = p[0] + r*cos(c), p[1] + r*sin(c), p[2] + .035*m
        rx, ry, rz = turn(*p, 2.4*g, .92*sqrt(g/26))
        out.append((rx, ry, rz + 2.3, SNOW))

    # 4. Pink Wrapping Cone
    h, c = np.mgrid[-1:1:120j, 0:2*pi:150j]
    r = (.09 + 1.12*clip(h, 0, 1) + .36*clip(-h, 0, 1)) * (1 + .05*abs(h)*cos(16*c))
    lip = 1.22 - .5*exp(-4*(1 + sin(c)))
    z = np.where(h > 0, h*lip, 1.15*h)
    out.append((r*cos(c), r*sin(c), z, C[2]))

    # 5. Cream Bow & Ribbon Tails
    t, w = np.mgrid[0:2*pi:150j, -1:1:13j]
    out.append((.68*sin(t), .1*w - .24 - .1*sin(t)**2, .27*sin(2*t) + .09*w + .03, SNOW))
    for side in [-1, 1]:
        u = t / (2*pi)
        out.append((side*(.5*u + .1*sin(5*u)) + .08*w, -.27 - .12*sin(4*u) + .03*w, -1.05*u, SNOW))

    # 6. Golden Light Spiral
    t, w = np.mgrid[0:1:420j, 0:1:2j]
    a, R = 5.2*pi*t, 1.18 + .42*sin(5*t + .4)
    out.append((R*cos(a), R*sin(a), -1.15 + 3.75*t + .004*w, GOLD))
    return out

# Flatten all grids into a 165,000+ glowing point cloud
pts = shape(bloom=1.0)
xs = np.concatenate([p[0].ravel() for p in pts])
ys = np.concatenate([p[1].ravel() for p in pts])
zs = np.concatenate([p[2].ravel() for p in pts])
cols = np.concatenate([np.full(p[0].size, p[3]) for p in pts])

print(f"Rendering {len(xs):,} glowing light points...")

# Use Scatter3d (WebGL point cloud) with additive-style glow
fig = go.Figure(data=[
    # Inner bright core dots
    go.Scatter3d(
        x=xs, y=ys, z=zs,
        mode='markers',
        marker=dict(size=1.6, color=cols, opacity=0.85),
        hoverinfo='skip'
    ),
    # Soft outer halo dots (sampled every 4th point for fast bloom effect)
    go.Scatter3d(
        x=xs[::4], y=ys[::4], z=zs[::4],
        mode='markers',
        marker=dict(size=4.5, color=cols[::4], opacity=0.14),
        hoverinfo='skip'
    )
])

fig.update_layout(
    paper_bgcolor='#090408',
    plot_bgcolor='#090408',
    showlegend=False,
    margin=dict(l=0, r=0, t=0, b=0),
    scene=dict(
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
        aspectmode='data',
        camera=dict(eye=dict(x=0, y=-2.5, z=0.45))
    )
)

# include_plotlyjs=True bundles Plotly inside the HTML so it works 100% offline with no white screen
fig.write_html("bouquet.html", auto_open=True, include_plotlyjs=True)
print("Done! Check your browser.")
'''

'''import numpy as np
from numpy import sin, cos, pi, clip, sqrt, exp
import plotly.graph_objects as go

C = ['#ff4d88', '#ffe8c8', '#c22e68']
GOLD, SNOW = '#ffc777', '#fff3e0'

def turn(x, y, z, a, e=0):
    x, z = x*cos(e) + z*sin(e), z*cos(e) - x*sin(e)
    return (x*cos(a) - y*sin(a), x*sin(a) + y*cos(a), z)

def snowflake_points(cx, cy, cz, scale, tilt_a, tilt_e):
    """Generates a 6-pointed crystalline snowflake made of glowing light dots."""
    pts_x, pts_y, pts_z = [], [], []
    # Main stem + two V-branches along each of the 6 arms
    arm_t = np.linspace(0, 1, 14)
    branch_t = np.linspace(0, 0.42, 7)
    
    for arm in range(6):
        ang = arm * pi / 3
        ca, sa = cos(ang), sin(ang)
        # Main arm
        lx, ly = arm_t * ca, arm_t * sa
        pts_x.append(lx)
        pts_y.append(ly)
        pts_z.append(np.zeros_like(lx))
        
        # Two V-shaped branches per arm
        for base in (0.45, 0.72):
            for side in (-1, 1):
                bang = ang + side * (pi / 3.5)
                bx = base * ca + branch_t * cos(bang)
                by = base * sa + branch_t * sin(bang)
                pts_x.append(bx)
                pts_y.append(by)
                pts_z.append(np.zeros_like(bx))

    fx = np.concatenate(pts_x) * scale
    fy = np.concatenate(pts_y) * scale
    fz = np.concatenate(pts_z) * scale
    rx, ry, rz = turn(fx, fy, fz, tilt_a, tilt_e)
    return rx + cx, ry + cy, rz + cz

def shape(bloom=1):
    s, q = np.mgrid[0:1:24j, -1:1:21j]
    out = []
    
    # 1. 10 Roses
    for k in range(10):
        a, e = 2.4*k - 1.2, .74*sqrt(k/10)
        size = 1.12 - .035*k
        for j in range(24):
            f = j / 24
            R = (.04 + .36*f*bloom) * (.4 + .6*s**.6) + .17*f*bloom*s**5 + .02*f*s**4*cos(9*q + j)
            z = (.56 - .2*f)*s*(1 - .24*abs(q)**1.6) - .14*f - .1*f*bloom*s**7
            t = 2.4*j + q*(1.05 - .25*f)
            p = (size*R*cos(t), size*R*sin(t), 1.85 + size*z)
            out.append((*turn(*p, a, e), C[k % 2]))

    # 2. 16 Golden Leaves
    for k in range(16):
        w = .13 * sin(pi*s**.8)
        p = turn(.5*s, q*w, 1.75 + .35*s - .1*abs(q), k)
        out.append((*turn(*p, 2.4*k, .55 + .02*k), GOLD))

    # 3. 260 Baby's Breath Clusters
    m, c = np.mgrid[0:1:7j, 0:2*pi:7j]
    for k in range(260):
        g = k // 10
        p = (.13*sin(4*k), .13*cos(7*k), 2.3 + .13*sin(9*k))
        r = .016 * sin(pi*m)
        p = p[0] + r*cos(c), p[1] + r*sin(c), p[2] + .035*m
        out.append((*turn(*p, 2.4*g, .92*sqrt(g/26)), SNOW))

    # 4. Pink Wrapping Cone
    h, c = np.mgrid[-1:1:120j, 0:2*pi:150j]
    r = (.09 + 1.12*clip(h, 0, 1) + .36*clip(-h, 0, 1)) * (1 + .05*abs(h)*cos(16*c))
    lip = 1.22 - .5*exp(-4*(1 + sin(c)))
    z = np.where(h > 0, h*lip, 1.15*h)
    out.append((r*cos(c), r*sin(c), z, C[2]))

    # 5. Cream Bow & Ribbon Tails
    t, w = np.mgrid[0:2*pi:150j, -1:1:13j]
    out.append((.68*sin(t), .1*w - .24 - .1*sin(t)**2, .27*sin(2*t) + .09*w + .03, SNOW))
    for side in [-1, 1]:
        u = t / (2*pi)
        out.append((side*(.5*u + .1*sin(5*u)) + .08*w, -.27 - .12*sin(4*u) + .03*w, -1.05*u, SNOW))

    # 6. Golden Light Spiral
    t, w = np.mgrid[0:1:420j, 0:1:2j]
    a, R = 5.2*pi*t, 1.18 + .42*sin(5*t + .4)
    out.append((R*cos(a), R*sin(a), -1.15 + 3.75*t + .004*w, GOLD))

    # 7. 35 Floating 3D Snowflakes & Ambient Stardust
    rng = np.random.default_rng(42)
    for _ in range(35):
        angle = rng.uniform(0, 2*pi)
        rad = rng.uniform(0.6, 2.2)
        cx, cy = rad * cos(angle), rad * sin(angle)
        cz = rng.uniform(-1.1, 3.1)
        scale = rng.uniform(0.06, 0.14)
        sx, sy, sz = snowflake_points(
            cx, cy, cz, scale,
            rng.uniform(0, 2*pi),
            rng.uniform(-0.6, 0.6)
        )
        out.append((sx, sy, sz, SNOW))

    # Tiny floating background sparkles
    spark_r = rng.uniform(0.4, 2.5, 450)
    spark_a = rng.uniform(0, 2*pi, 450)
    spark_z = rng.uniform(-1.3, 3.3, 450)
    out.append((spark_r * cos(spark_a), spark_r * sin(spark_a), spark_z, SNOW))

    return out

# Flatten all grids into a glowing point cloud
pts = shape(bloom=1.0)
xs = np.concatenate([p[0].ravel() for p in pts])
ys = np.concatenate([p[1].ravel() for p in pts])
zs = np.concatenate([p[2].ravel() for p in pts])
cols = np.concatenate([np.full(p[0].size, p[3]) for p in pts])

fig = go.Figure(data=[
    go.Scatter3d(
        x=xs, y=ys, z=zs,
        mode='markers',
        marker=dict(size=1.4, color=cols, opacity=0.9),
        hoverinfo='skip'
    ),
    go.Scatter3d(
        x=xs[::3], y=ys[::3], z=zs[::3],
        mode='markers',
        marker=dict(size=4.2, color=cols[::3], opacity=0.13),
        hoverinfo='skip'
    )
])

fig.update_layout(
    paper_bgcolor='#090408',
    plot_bgcolor='#090408',
    showlegend=False,
    margin=dict(l=0, r=0, t=0, b=0),
    scene=dict(
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
        aspectmode='data',
        camera=dict(eye=dict(x=0, y=-2.4, z=0.65))
    )
)

fig.write_html("bouquet.html", auto_open=True, include_plotlyjs=True)
print("Done! Opened bouquet.html with 3D snowflakes.")
'''

import numpy as np
from numpy import sin, cos, pi, clip, sqrt, exp
import plotly.graph_objects as go

C = ['#ff4d88', '#ffe8c8', '#c22e68']
GOLD, SNOW = '#ffc777', '#fff3e0'

def turn(x, y, z, a, e=0):
    x, z = x*cos(e) + z*sin(e), z*cos(e) - x*sin(e)
    return (x*cos(a) - y*sin(a), x*sin(a) + y*cos(a), z)

def snowflake_points(cx, cy, cz, scale, tilt_a, tilt_e):
    pts_x, pts_y, pts_z = [], [], []
    arm_t = np.linspace(0, 1, 12)
    branch_t = np.linspace(0, 0.42, 6)
    for arm in range(6):
        ang = arm * pi / 3
        ca, sa = cos(ang), sin(ang)
        pts_x.append(arm_t * ca)
        pts_y.append(arm_t * sa)
        pts_z.append(np.zeros_like(arm_t))
        for base in (0.45, 0.72):
            for side in (-1, 1):
                bang = ang + side * (pi / 3.5)
                pts_x.append(base * ca + branch_t * cos(bang))
                pts_y.append(base * sa + branch_t * sin(bang))
                pts_z.append(np.zeros_like(branch_t))
    fx = np.concatenate(pts_x) * scale
    fy = np.concatenate(pts_y) * scale
    fz = np.concatenate(pts_z) * scale
    rx, ry, rz = turn(fx, fy, fz, tilt_a, tilt_e)
    return rx + cx, ry + cy, rz + cz

def shape(bloom=1.0):
    s, q = np.mgrid[0:1:20j, -1:1:17j]
    out = []
    
    # 1. 10 Roses
    for k in range(10):
        a, e = 2.4*k - 1.2, .74*sqrt(k/10)
        size = 1.12 - .035*k
        for j in range(20):
            f = j / 20
            R = (.04 + .36*f*bloom) * (.4 + .6*s**.6) + .17*f*bloom*s**5 + .02*f*s**4*cos(9*q + j)
            z = (.56 - .2*f)*s*(1 - .24*abs(q)**1.6) - .14*f - .1*f*bloom*s**7
            t = 2.4*j + q*(1.05 - .25*f)
            p = (size*R*cos(t), size*R*sin(t), 1.85 + size*z)
            out.append((*turn(*p, a, e), C[k % 2]))

    # 2. 16 Golden Leaves
    for k in range(16):
        w = .13 * sin(pi*s**.8)
        p = turn(.5*s, q*w, 1.75 + .35*s - .1*abs(q), k)
        out.append((*turn(*p, 2.4*k, .55 + .02*k), GOLD))

    # 3. 260 Baby's Breath Clusters
    m, c = np.mgrid[0:1:6j, 0:2*pi:6j]
    for k in range(260):
        g = k // 10
        p = (.13*sin(4*k), .13*cos(7*k), 2.3 + .13*sin(9*k))
        r = .016 * sin(pi*m)
        p = p[0] + r*cos(c), p[1] + r*sin(c), p[2] + .035*m
        out.append((*turn(*p, 2.4*g, .92*sqrt(g/26)), SNOW))

    # 4. Pink Wrapping Cone
    h, c = np.mgrid[-1:1:95j, 0:2*pi:120j]
    r = (.09 + 1.12*clip(h, 0, 1) + .36*clip(-h, 0, 1)) * (1 + .05*abs(h)*cos(16*c))
    lip = 1.22 - .5*exp(-4*(1 + sin(c)))
    z = np.where(h > 0, h*lip, 1.15*h)
    out.append((r*cos(c), r*sin(c), z, C[2]))

    # 5. Cream Bow & Ribbon Tails
    t, w = np.mgrid[0:2*pi:120j, -1:1:11j]
    out.append((.68*sin(t), .1*w - .24 - .1*sin(t)**2, .27*sin(2*t) + .09*w + .03, SNOW))
    for side in [-1, 1]:
        u = t / (2*pi)
        out.append((side*(.5*u + .1*sin(5*u)) + .08*w, -.27 - .12*sin(4*u) + .03*w, -1.05*u, SNOW))

    # 6. Golden Light Spiral
    t, w = np.mgrid[0:1:350j, 0:1:2j]
    a, R = 5.2*pi*t, 1.18 + .42*sin(5*t + .4)
    out.append((R*cos(a), R*sin(a), -1.15 + 3.75*t + .004*w, GOLD))

    # 7. 35 Floating 3D Snowflakes & Stardust
    rng = np.random.default_rng(42)
    for _ in range(35):
        angle = rng.uniform(0, 2*pi)
        rad = rng.uniform(0.65, 2.2)
        sx, sy, sz = snowflake_points(
            rad * cos(angle), rad * sin(angle), rng.uniform(-1.1, 3.1),
            rng.uniform(0.06, 0.14), rng.uniform(0, 2*pi), rng.uniform(-0.6, 0.6)
        )
        out.append((sx, sy, sz, SNOW))

    spark_r = rng.uniform(0.4, 2.5, 450)
    spark_a = rng.uniform(0, 2*pi, 450)
    spark_z = rng.uniform(-1.3, 3.3, 450)
    out.append((spark_r * cos(spark_a), spark_r * sin(spark_a), spark_z, SNOW))

    xs = np.concatenate([p[0].ravel() for p in out])
    ys = np.concatenate([p[1].ravel() for p in out])
    zs = np.concatenate([p[2].ravel() for p in out])
    cols = np.concatenate([np.full(p[0].size, p[3]) for p in out])
    return xs, ys, zs, cols

# Generate base target coordinates & random scattered stardust starting cloud
x_end, y_end, z_end, cols = shape(bloom=1.0)
n_pts = len(x_end)
rng = np.random.default_rng(99)

# Initial scattered stardust galaxy cloud (wide swirling disk)
init_r = rng.exponential(scale=1.35, size=n_pts)
init_a = rng.uniform(0, 2*pi, size=n_pts)
x_start = init_r * cos(init_a)
y_start = init_r * sin(init_a)
z_start = rng.normal(loc=1.1, scale=0.85, size=n_pts)

# Build 18 smooth animation frames from Scattered Stardust -> Full Blooming Bouquet
n_frames = 18
frames = []
slider_steps = []

for i in range(n_frames):
    progress = i / (n_frames - 1)  # 0.0 -> 1.0
    # Smooth cubic ease-out curve so particles decelerate gracefully into place
    ease = 1 - (1 - progress)**3
    
    # Petals open from tight buds (0.15) to full bloom (1.0) as particles gather
    bloom_val = 0.15 + 0.85 * ease
    bx, by, bz, _ = shape(bloom=bloom_val)
    
    # Blend between scattered stardust and blooming bouquet + subtle vortex swirl
    swirl = (1 - ease) * 2.2
    cx = (1 - ease) * x_start + ease * bx
    cy = (1 - ease) * y_start + ease * by
    cz = (1 - ease) * z_start + ease * bz
    
    fx = cx * cos(swirl) - cy * sin(swirl)
    fy = cx * sin(swirl) + cy * cos(swirl)
    
    frame_name = f"frame_{i}"
    frames.append(go.Frame(
        name=frame_name,
        data=[
            go.Scatter3d(x=fx, y=fy, z=cz),
            go.Scatter3d(x=fx[::4], y=fy[::4], z=cz[::4])
        ]
    ))
    slider_steps.append(dict(
        method="animate",
        args=[[frame_name], dict(mode="immediate", frame=dict(duration=60, redraw=True), transition=dict(duration=0))],
        label=f"{int(progress*100)}%"
    ))

# Start at Frame 0 (Scattered Stardust) so you can watch it come together!
f0_x, f0_y, f0_z = frames[0].data[0].x, frames[0].data[0].y, frames[0].data[0].z

fig = go.Figure(
    data=[
        go.Scatter3d(
            x=f0_x, y=f0_y, z=f0_z,
            mode='markers',
            marker=dict(size=1.5, color=cols, opacity=0.9),
            hoverinfo='skip'
        ),
        go.Scatter3d(
            x=f0_x[::4], y=f0_y[::4], z=f0_z[::4],
            mode='markers',
            marker=dict(size=4.2, color=cols[::4], opacity=0.13),
            hoverinfo='skip'
        )
    ],
    frames=frames
)

fig.update_layout(
    paper_bgcolor='#090408',
    plot_bgcolor='#090408',
    showlegend=False,
    margin=dict(l=0, r=0, t=0, b=40),
    scene=dict(
        xaxis=dict(visible=False, range=[-2.8, 2.8]),
        yaxis=dict(visible=False, range=[-2.8, 2.8]),
        zaxis=dict(visible=False, range=[-1.6, 3.6]),
        aspectmode='data',
        camera=dict(eye=dict(x=0, y=-2.5, z=0.6))
    ),
    updatemenus=[dict(
        type="buttons",
        showactive=False,
        x=0.04, y=0.06,
        bgcolor='#1f101a',
        bordercolor='#ff4d88',
        font=dict(color='#fff3e0', size=14),
        buttons=[
            dict(
                label="▶ Bloom",
                method="animate",
                args=[None, dict(frame=dict(duration=70, redraw=True), fromcurrent=True, transition=dict(duration=0))]
            ),
            dict(
                label="⏸ Pause",
                method="animate",
                args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")]
            )
        ]
    )],
    sliders=[dict(
        active=0,
        x=0.18, len=0.78, y=0.06,
        bgcolor='#1f101a',
        bordercolor='#ff4d88',
        tickcolor='#fff3e0',
        font=dict(color='#fff3e0', size=10),
        steps=slider_steps
    )]
)

fig.write_html("bouquet.html", auto_open=True, include_plotlyjs=True)
print("Done! Click '▶ Bloom' in the bottom-left corner of your browser.")

